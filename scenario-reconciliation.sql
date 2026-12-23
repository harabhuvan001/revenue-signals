-- December 2026 scenario, entirely synthetic. Tested in SQLite 3.
-- The two sources below are generated fixtures, not a row-level reconstruction
-- of the weekly chart. They reproduce the 7 Dec partner-channel audit only.
WITH RECURSIVE n(i) AS (
  SELECT 1 UNION ALL SELECT i+1 FROM n WHERE i < 100
),
form_events(event_id, received_at_utc, raw_submission_id) AS (
  SELECT i, '2026-12-07 09:00:00', printf('DEMO-%03d', i) FROM n
  UNION ALL
  SELECT 100+i, '2026-12-07 09:03:00', printf(' demo-%03d ', i) FROM n WHERE i <= 15
  UNION ALL
  SELECT 115+i, '2026-12-07 09:10:00',
    CASE WHEN i <= 3 THEN NULL ELSE 'bad' END FROM n WHERE i <= 6
),
crm(raw_submission_id) AS (
  SELECT printf('DEMO-%03d', i) FROM n WHERE i <= 44
),
normalized AS (
  SELECT event_id, received_at_utc,
         NULLIF(UPPER(TRIM(raw_submission_id)), '') AS submission_id
  FROM form_events
  WHERE received_at_utc >= '2026-12-07' AND received_at_utc < '2026-12-14'
),
valid AS (
  SELECT * FROM normalized WHERE submission_id GLOB 'DEMO-[0-9][0-9][0-9]'
),
dedup AS (
  SELECT DISTINCT submission_id FROM valid
),
reconciled AS (
  SELECT d.submission_id,
    EXISTS (SELECT 1 FROM crm WHERE UPPER(TRIM(crm.raw_submission_id)) = d.submission_id) AS in_crm
  FROM dedup d
)
SELECT
  (SELECT COUNT(*) FROM normalized) AS source_events,
  (SELECT COUNT(*) FROM valid) - COUNT(*) AS duplicates_removed,
  (SELECT COUNT(*) FROM normalized) - (SELECT COUNT(*) FROM valid) AS quarantined,
  SUM(in_crm) AS already_in_crm,
  SUM(1-in_crm) AS missing_from_crm,
  COUNT(*) AS reconciled_unique_requests
FROM reconciled;
-- Expected: 121 | 15 | 6 | 44 | 56 | 100

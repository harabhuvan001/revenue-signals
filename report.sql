-- Count invoices at country-month grain. Orders are not additive across arbitrary market groupings.
WITH typed AS (
  SELECT *,
    CASE WHEN qty > 0 AND price > 0 AND NOT cancelled THEN 'sale'
         WHEN qty < 0 AND price > 0 THEN 'credit'
         ELSE 'excluded' END AS kind,
    CASE WHEN market='United Kingdom' THEN 'UK'
         WHEN market='Unspecified' OR market IS NULL THEN 'Unspecified'
         ELSE 'Outside UK' END AS region
  FROM transactions
), summarized AS (
  SELECT month, region,
    SUM(CASE WHEN kind='sale' THEN amount_pence ELSE 0 END) AS gross,
    SUM(CASE WHEN kind='credit' THEN -amount_pence ELSE 0 END) AS credits,
    COUNT(DISTINCT CASE WHEN kind='sale' THEN invoice END) AS orders,
    SUM(CASE WHEN kind='excluded' THEN 1 ELSE 0 END) AS excluded,
    SUM(CASE WHEN kind='credit' AND NOT cancelled THEN 1 ELSE 0 END) AS unmarked_credits
  FROM typed WHERE month IS NOT NULL GROUP BY month, region
)
SELECT *, gross-credits AS net FROM summarized ORDER BY month, region;


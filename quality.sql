SELECT COUNT(*) AS source_rows,
  SUM(customer IS NULL) AS missing_customer,
  SUM(month IS NULL) AS missing_month,
  SUM(price <= 0 OR price IS NULL) AS nonpositive_price,
  SUM(qty < 0 AND price > 0 AND NOT cancelled) AS unmarked_credits,
  SUM(qty > 0 AND cancelled) AS cancelled_positive,
  SUM(qty > 0 AND price > 0 AND NOT cancelled) AS sales_rows,
  SUM(qty < 0 AND price > 0) AS credit_rows
FROM transactions;

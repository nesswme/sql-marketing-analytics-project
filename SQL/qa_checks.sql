-- Find duplicates
SELECT user_id, COUNT(*)
FROM marketing_data
GROUP BY user_id
HAVING COUNT(*) > 1;

-- Missing values
SELECT *
FROM marketing_data
WHERE purchase_amount IS NULL;

-- Invalid timestamps
SELECT *
FROM marketing_data
WHERE timestamp > DATE('now');
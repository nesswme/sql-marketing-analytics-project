-- Total revenue
SELECT SUM(purchase_amount) AS total_revenue
FROM marketing_data;

-- Conversion rate
SELECT 
    COUNT(CASE WHEN status = 'converted' THEN 1 END) * 1.0 / COUNT(*) AS conversion_rate
FROM marketing_data;

-- Revenue by campaign
SELECT campaign, SUM(purchase_amount)
FROM marketing_data
GROUP BY campaign;
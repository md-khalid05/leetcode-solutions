-- Write your PostgreSQL query statement below
WITH total_weight_calc AS(
    SELECT
    person_name,
    turn,
    SUM(Weight) OVER (ORDER BY Turn ASC RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS Total    
FROM 
Queue
)
SELECT person_name 
FROM 
total_weight_calc
WHERE Total <= 1000
ORDER BY turn Desc
LIMIT 1;


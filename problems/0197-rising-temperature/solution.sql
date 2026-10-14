-- Write your PostgreSQL query statement below


--  WITH temp AS(SELECT
--     id,
--     temperature,
--     LAG(temperature) OVER(ORDER BY id) as yesterday
--     FROM Weather)

-- SELECT id 
-- FROM temp
-- WHERE temperature > yesterday;



SELECT w1.id
FROM Weather w1
JOIN Weather w2
    ON w1.recordDate = w2.recordDate + INTERVAL '1 day'
WHERE w1.temperature > w2.temperature;


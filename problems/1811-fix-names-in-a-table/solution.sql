-- Write your PostgreSQL query statement below

WITH CTE_temp_Users AS 
    (SELECT
    user_id,
    CONCAT(UPPER(LEFT(name,1)),  LOWER(SUBSTRING(name,2))) AS name
    FROM Users
    )
SELECT user_id,
name
FROM CTE_temp_Users
ORDER BY user_id ;


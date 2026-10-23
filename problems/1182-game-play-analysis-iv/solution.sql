-- Write your PostgreSQL query statement below
with firstLogin AS (SELECT 
player_id,
MIN(event_date) AS first_date
FROM Activity
GROUP BY player_id)

SELECT
ROUND(COUNT(a.player_id)::NUMERIC / (SELECT COUNT(*) FROM firstLogin),2) AS Fraction
FROM firstLogin f
INNER JOIN Activity a
ON f.player_id = a.player_id
AND a.event_date = f.first_date + 1;

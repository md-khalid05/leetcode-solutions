-- Write your PostgreSQL query statement below
SELECT
employee_id 
FROM Employees
WHERE salary < 30000 and manager_id NOT IN (select employee_id FROM Employees)
ORDER BY employee_id ;


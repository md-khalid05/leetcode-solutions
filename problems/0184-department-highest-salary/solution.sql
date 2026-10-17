-- Write your PostgreSQL query statement below


WITH CTE_t_3_salary AS
(
    SELECT d.name AS department,
    e.name AS employee,
    e.salary as salary,
    DENSE_RANK() OVER(PARTITION BY d.name ORDER BY e.salary DESC) as Rank 
    FROM Employee e
    INNER JOIN Department d
    ON e.departmentId = d.id 
)
SELECT department AS Department,employee AS Employee,
salary AS Salary
FROM CTE_t_3_salary
WHERE Rank = 1
ORDER BY department ASC,salary DESC;


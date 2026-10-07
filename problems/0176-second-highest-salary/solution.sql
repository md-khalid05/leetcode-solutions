-- Write your PostgreSQL query statement below
SELECT MAX(SALARY) AS SecondHighestSalary
FROM Employee
WHERE Salary < (SELECT MAX(Salary) FROM Employee);




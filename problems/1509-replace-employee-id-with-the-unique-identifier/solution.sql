-- Write your PostgreSQL query statement below


SELECT a.unique_id AS unique_id, 
b.name AS name 
FROM Employees AS b
left join
EmployeeUNI AS a
ON a.id = b.id;

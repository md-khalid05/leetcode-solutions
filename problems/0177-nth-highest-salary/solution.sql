CREATE FUNCTION getNthHighestSalary(N INT) RETURNS INT
BEGIN
  RETURN (
      # Write your MySQL query statement below.
        SELECT MAX(m.salary)
    FROM Employee m
    WHERE (
      SELECT COUNT(DISTINCT o.salary)
      FROM Employee o
      WHERE o.salary>m.salary
    ) = N-1
  );
END

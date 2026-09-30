CREATE OR REPLACE FUNCTION NthHighestSalary(N INT) RETURNS TABLE (Salary INT) AS $$
BEGIN
  RETURN QUERY (
    -- Write your PostgreSQL query statement below.
     SELECT MAX(m.salary)
    FROM Employee m
    WHERE (
      SELECT COUNT(DISTINCT o.salary)
      FROM Employee o
      WHERE o.salary>m.salary
    ) = N-1

      
  );
END;
$$ LANGUAGE plpgsql;

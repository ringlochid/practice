# Write your MySQL query statement below
SELECT DISTINCT MAX(salary) AS SecondHighestSalary
FROM Employee 
WHERE id NOT IN (
    SELECT id 
    FROM Employee 
    WHERE salary >= ALL(SELECT salary FROM Employee)
);
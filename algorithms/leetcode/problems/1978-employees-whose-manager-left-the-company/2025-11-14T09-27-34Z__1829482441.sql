-- Write your PostgreSQL query statement below
SELECT employee_id
FROM Employees
WHERE  salary < 30000 AND manager_id IS NOT NULL AND employee_id not in(
    SELECT e.employee_id
    FROM Employees e JOIN Employees m ON e.manager_id = m.employee_id
)
ORDER BY employee_id
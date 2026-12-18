-- Write your PostgreSQL query statement below

WITH ranked AS (
  SELECT
    e.*,
    DENSE_RANK() OVER (PARTITION BY company ORDER BY salary, id) AS rank_of_salary
  FROM Employee e
),
stats AS (
  SELECT
    company,
    COUNT(*) AS cnt,
    CASE WHEN COUNT(*) % 2 = 0 THEN 2 ELSE 1 END AS parity,
    COUNT(*) / 2 + 1
      - CASE WHEN COUNT(*) % 2 = 0 THEN 2 ELSE 1 END AS off_set
  FROM Employee
  GROUP BY company
)
SELECT r.id, r.company, r.salary
FROM ranked r
JOIN stats s USING (company)
WHERE r.rank_of_salary > s.off_set
  AND r.rank_of_salary <= s.off_set + s.parity;
-- Write your PostgreSQL query statement below
SELECT DISTINCT p.id,
(CASE
WHEN p.p_id IS NULL THEN 'Root'
WHEN c.id IS NULL THEN 'Leaf'
ELSE 'Inner'
END) AS type
FROM Tree p
LEFT JOIN Tree c ON c.p_id = p.id
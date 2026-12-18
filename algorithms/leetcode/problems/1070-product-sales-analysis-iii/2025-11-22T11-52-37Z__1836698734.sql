-- Write your PostgreSQL query statement below
SELECT
    product_id,
    year AS first_year,
    quantity,
    price
FROM (
    SELECT
        product_id,
        year,
        quantity,
        price,
        MIN(year) OVER (PARTITION BY product_id) AS min_year
    FROM Sales
) AS t
WHERE year = min_year;
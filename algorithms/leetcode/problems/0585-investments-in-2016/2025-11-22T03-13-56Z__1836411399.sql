-- Write your PostgreSQL query statement below
WITH not_unique_policyholders AS(
    SELECT DISTINCT i1.pid AS rule_out_pid
    FROM Insurance i1
    JOIN Insurance i2 ON i1.lat = i2.lat and i1.lon = i2.lon
    WHERE i1.pid <> i2.pid
)
, valid_policyholders AS(
    SELECT DISTINCT i1.pid AS valid_pid
    FROM Insurance i1
    JOIN Insurance i2 ON i1.tiv_2015 = i2.tiv_2015
    WHERE i1.pid <> i2.pid
)
SELECT round(SUM(tiv_2016)::numeric, 2) AS tiv_2016
FROM Insurance
WHERE pid NOT IN (
    SELECT *
    FROM not_unique_policyholders
) AND pid IN (
    SELECT *
    FROM valid_policyholders
);
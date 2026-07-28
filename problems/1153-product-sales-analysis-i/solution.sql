-- Write your PostgreSQL query statement below


SELECT p.product_name AS product_name,
s.year AS year, s.price AS price
From Sales AS s
Join
Product AS p
ON p.product_id = s.product_id;

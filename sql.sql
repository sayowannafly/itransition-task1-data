SELECT COUNT(*) FROM books

SELECT * FROM books

SELECT year, COUNT(*) as total_books,ROUND(AVG(REPLACE(REPLACE(price, '€', ''), '$', '')::NUMERIC * CASE WHEN price LIKE '€%' THEN 1.2 ELSE 1 END), 2) as avg_usd FROM books GROUP BY year ORDER BY year;
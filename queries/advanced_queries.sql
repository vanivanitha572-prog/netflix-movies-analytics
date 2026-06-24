SELECT genre,
COUNT(*)
FROM Movies
GROUP BY genre;
SELECT year,
COUNT(*)
FROM Movies
GROUP BY year;
SELECT title,
rating
FROM Movies
ORDER BY rating DESC
LIMIT 5;
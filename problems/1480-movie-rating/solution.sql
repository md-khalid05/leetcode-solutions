(
    SELECT u.name AS results
    FROM Users u
    INNER JOIN MovieRating mr USING (user_id)
    GROUP BY u.user_id, u.name
    ORDER BY COUNT(mr.rating) DESC, u.name ASC
    LIMIT 1
)
UNION ALL
(
    SELECT m.title AS results
    FROM Movies m
    INNER JOIN MovieRating mr USING (movie_id)
    WHERE mr.created_at BETWEEN '2020-02-01' AND '2020-02-29'
    GROUP BY m.movie_id, m.title
    ORDER BY AVG(mr.rating) DESC, m.title ASC
    LIMIT 1
);

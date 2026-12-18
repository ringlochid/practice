WITH answer AS (
    SELECT
        (SELECT name
         FROM Users
         WHERE user_id IN (
             SELECT user_id
             FROM MovieRating
             GROUP BY user_id
             HAVING COUNT(*) = (
                SELECT COUNT(*)
                FROM MovieRating
                GROUP BY user_id
                ORDER BY COUNT(*) DESC
                LIMIT 1
             )
            )
        ORDER BY name
        LIMIT 1
        ) AS most_rated_user,

        (SELECT m.title
         FROM Movies m
         JOIN MovieRating r ON m.movie_id = r.movie_id
         WHERE r.created_at >= '2020-02-01'
           AND r.created_at <  '2020-03-01'
         GROUP BY m.movie_id, m.title
         ORDER BY AVG(r.rating) DESC, m.title ASC
         LIMIT 1
        ) AS top_movie
)
SELECT most_rated_user AS results FROM answer
UNION ALL
SELECT top_movie AS results FROM answer;
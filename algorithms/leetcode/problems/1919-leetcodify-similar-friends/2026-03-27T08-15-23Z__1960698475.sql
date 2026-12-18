-- Write your PostgreSQL query statement below

WITH distinct_listens AS (
    SELECT DISTINCT *
    FROM Listens
), valid_pairs_for_sim AS (
    SELECT DISTINCT f.user1_id AS from_user_id, l.song_id, l.day, f.user2_id AS to_user_id
    FROM Friendship f
    JOIN distinct_listens l ON f.user2_id = l.user_id
)
SELECT DISTINCT l.user_id AS user1_id, vpfs.to_user_id AS user2_id
FROM distinct_listens l
JOIN valid_pairs_for_sim vpfs
ON l.user_id = vpfs.from_user_id
AND l.song_id = vpfs.song_id
AND l.day = vpfs.day
GROUP BY l.day, l.user_id, vpfs.to_user_id
HAVING COUNT(*) >= 3

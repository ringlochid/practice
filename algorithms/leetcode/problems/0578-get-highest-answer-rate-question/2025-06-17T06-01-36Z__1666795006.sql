-- Write your PostgreSQL query statement below
WITH stats AS (
  SELECT
    question_id,
    SUM(CASE WHEN action = 'show' THEN 1 ELSE 0 END) AS show_count,
    SUM(CASE WHEN action = 'answer' THEN 1 ELSE 0 END) AS answer_count
  FROM SurveyLog
  GROUP BY question_id
),
rates AS (
  SELECT
    question_id,
    CASE 
      WHEN show_count = 0 THEN 0
      ELSE 1.0 * answer_count / show_count
    END AS answer_rate
  FROM stats
)
SELECT question_id AS survey_log
FROM rates
ORDER BY answer_rate DESC, question_id ASC
LIMIT 1;
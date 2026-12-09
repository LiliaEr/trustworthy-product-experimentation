-- Даты определяются по суффиксам таблиц, а не по содержимому событий.
WITH daily_tables AS (
  SELECT
    SAFE.PARSE_DATE('%Y%m%d', SUBSTR(table_name, 8)) AS table_date
  FROM `firebase-public-project.analytics_153293282.INFORMATION_SCHEMA.TABLES`
  WHERE REGEXP_CONTAINS(table_name, r'^events_[0-9]{8}$')
)
SELECT
  COUNT(*) AS daily_table_count,
  MIN(table_date) AS first_date,
  MAX(table_date) AS last_date,
  DATE_DIFF(MAX(table_date), MIN(table_date), DAY) + 1 AS calendar_days,
  COUNTIF(table_date IS NULL) AS invalid_date_count,
  DATE_DIFF(MAX(table_date), MIN(table_date), DAY) + 1
    - COUNT(DISTINCT table_date) AS missing_day_count
FROM daily_tables;

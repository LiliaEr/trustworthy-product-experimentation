SELECT
  column_name,
  data_type,
  is_nullable,
  COUNT(DISTINCT table_name) AS table_count
FROM `firebase-public-project.analytics_153293282.INFORMATION_SCHEMA.COLUMNS`
WHERE REGEXP_CONTAINS(table_name, r'^events_[0-9]{8}$')
  AND table_name BETWEEN 'events_20180612' AND 'events_20181003'
GROUP BY column_name, data_type, is_nullable
ORDER BY column_name, data_type, is_nullable;

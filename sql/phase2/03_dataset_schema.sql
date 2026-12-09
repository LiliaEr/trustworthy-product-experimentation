-- Верхнеуровневые столбцы одной таблицы в исходном порядке.
SELECT
  column_name,
  data_type,
  is_nullable,
  ordinal_position
FROM `firebase-public-project.analytics_153293282.INFORMATION_SCHEMA.COLUMNS`
WHERE table_name = 'events_20180612'
ORDER BY ordinal_position;

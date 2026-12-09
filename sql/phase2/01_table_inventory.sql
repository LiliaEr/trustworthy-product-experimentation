-- Только ежедневные таблицы с именем events_YYYYMMDD.
SELECT
  table_name,
  table_type
FROM `firebase-public-project.analytics_153293282.INFORMATION_SCHEMA.TABLES`
WHERE REGEXP_CONTAINS(table_name, r'^events_[0-9]{8}$')
ORDER BY table_name;

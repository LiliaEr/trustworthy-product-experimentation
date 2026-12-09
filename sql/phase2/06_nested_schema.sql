SELECT
  column_name,
  field_path,
  data_type
FROM `firebase-public-project.analytics_153293282.INFORMATION_SCHEMA.COLUMN_FIELD_PATHS`
WHERE table_name = 'events_20180612'
ORDER BY column_name, field_path;

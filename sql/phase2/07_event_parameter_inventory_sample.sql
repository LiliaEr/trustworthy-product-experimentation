SELECT
  event_name,
  parameter.key AS parameter_key,
  COUNT(*) AS parameter_record_count,
  COUNTIF(parameter.value.string_value IS NOT NULL) AS non_null_string_count,
  COUNTIF(parameter.value.int_value IS NOT NULL) AS non_null_int_count,
  COUNTIF(parameter.value.float_value IS NOT NULL) AS non_null_float_count,
  COUNTIF(parameter.value.double_value IS NOT NULL) AS non_null_double_count
FROM `firebase-public-project.analytics_153293282.events_20180612`
CROSS JOIN UNNEST(event_params) AS parameter
GROUP BY event_name, parameter_key
ORDER BY event_name, parameter_key;

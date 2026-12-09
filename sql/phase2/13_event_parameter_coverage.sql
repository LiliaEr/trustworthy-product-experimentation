-- Each ARRAY subquery is evaluated inside one original event row.
WITH per_event AS (
  SELECT
    event_name,
    COUNT(*) OVER (PARTITION BY event_name) AS total_source_events,
    COUNTIF(ARRAY_LENGTH(event_params) = 0)
      OVER (PARTITION BY event_name) AS empty_parameter_array_events,
    ARRAY(
      SELECT AS STRUCT
        p.key AS parameter_key,
        COUNT(*) AS parameter_records,
        COUNTIF(p.value.string_value IS NOT NULL) AS string_values,
        COUNTIF(p.value.int_value IS NOT NULL) AS int_values,
        COUNTIF(p.value.float_value IS NOT NULL) AS float_values,
        COUNTIF(p.value.double_value IS NOT NULL) AS double_values,
        COUNTIF(p.value.string_value IS NULL AND p.value.int_value IS NULL
          AND p.value.float_value IS NULL AND p.value.double_value IS NULL)
          AS all_null_values,
        COUNTIF(
          CAST(p.value.string_value IS NOT NULL AS INT64)
          + CAST(p.value.int_value IS NOT NULL AS INT64)
          + CAST(p.value.float_value IS NOT NULL AS INT64)
          + CAST(p.value.double_value IS NOT NULL AS INT64) > 1
        ) AS multiple_type_values
      FROM UNNEST(event_params) AS p
      GROUP BY p.key
    ) AS keys_in_event
  FROM `firebase-public-project.analytics_153293282.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003'
)
SELECT
  IF(GROUPING(k.parameter_key) = 1, 'event_summary', 'parameter') AS row_type,
  event_name,
  k.parameter_key,
  MAX(total_source_events) AS total_source_events,
  MAX(empty_parameter_array_events) AS empty_parameter_array_events,
  IF(GROUPING(k.parameter_key) = 1, NULL,
    COUNTIF(k IS NOT NULL)) AS source_events_with_key,
  IF(GROUPING(k.parameter_key) = 1, NULL,
    SUM(k.parameter_records)) AS parameter_record_count,
  IF(GROUPING(k.parameter_key) = 1, NULL,
    SAFE_DIVIDE(COUNTIF(k IS NOT NULL), MAX(total_source_events))) AS event_coverage,
  IF(GROUPING(k.parameter_key) = 1, NULL, SUM(k.string_values)) AS non_null_string_count,
  IF(GROUPING(k.parameter_key) = 1, NULL, SUM(k.int_values)) AS non_null_int_count,
  IF(GROUPING(k.parameter_key) = 1, NULL, SUM(k.float_values)) AS non_null_float_count,
  IF(GROUPING(k.parameter_key) = 1, NULL, SUM(k.double_values)) AS non_null_double_count,
  IF(GROUPING(k.parameter_key) = 1, NULL, SUM(k.all_null_values)) AS all_null_value_count,
  IF(GROUPING(k.parameter_key) = 1, NULL, SUM(k.multiple_type_values)) AS multiple_type_value_count,
  IF(GROUPING(k.parameter_key) = 1, NULL,
    COUNTIF(k.parameter_records > 1)) AS source_events_with_repeated_key
FROM per_event
LEFT JOIN UNNEST(keys_in_event) AS k ON TRUE
GROUP BY GROUPING SETS ((event_name, k.parameter_key), (event_name))
HAVING GROUPING(k.parameter_key) = 1 OR COUNTIF(k IS NOT NULL) > 0
ORDER BY event_name, row_type, parameter_key;

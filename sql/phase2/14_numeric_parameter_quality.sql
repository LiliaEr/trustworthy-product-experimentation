-- Each populated numeric slot is a separate observation; conflicting slots
-- are retained, never silently selected by COALESCE. Type is kept in the output.
WITH numeric_slots AS (
  SELECT
    event_name,
    p.key AS parameter_key,
    slot.storage_type,
    slot.numeric_value
  FROM `firebase-public-project.analytics_153293282.events_*`
  CROSS JOIN UNNEST(event_params) AS p
  CROSS JOIN UNNEST([
    STRUCT('INT64' AS storage_type, CAST(p.value.int_value AS FLOAT64) AS numeric_value),
    STRUCT('FLOAT' AS storage_type, p.value.float_value AS numeric_value),
    STRUCT('DOUBLE' AS storage_type, p.value.double_value AS numeric_value)
  ]) AS slot
  WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003'
    AND p.key IN ('engagement_time_msec', 'level', 'score', 'time', 'value')
    AND slot.numeric_value IS NOT NULL
), classified AS (
  SELECT *,
    NOT IS_NAN(numeric_value) AND NOT IS_INF(numeric_value) AS is_finite
  FROM numeric_slots
)
SELECT
  event_name,
  parameter_key,
  storage_type,
  COUNT(*) AS numeric_value_count,
  COUNTIF(is_finite) AS finite_value_count,
  COUNTIF(is_finite AND numeric_value < 0) AS negative_finite_count,
  COUNTIF(is_finite AND numeric_value = 0) AS zero_finite_count,
  COUNTIF(is_finite AND numeric_value != TRUNC(numeric_value)) AS fractional_finite_count,
  COUNTIF(IS_NAN(numeric_value)) AS nan_count,
  COUNTIF(IS_INF(numeric_value)) AS infinity_count,
  MIN(IF(is_finite, numeric_value, NULL)) AS min_finite_value,
  MAX(IF(is_finite, numeric_value, NULL)) AS max_finite_value,
  APPROX_QUANTILES(IF(is_finite, numeric_value, NULL), 100 IGNORE NULLS)[SAFE_OFFSET(50)]
    AS approx_median,
  APPROX_QUANTILES(IF(is_finite, numeric_value, NULL), 100 IGNORE NULLS)[SAFE_OFFSET(95)]
    AS approx_p95,
  APPROX_QUANTILES(IF(is_finite, numeric_value, NULL), 100 IGNORE NULLS)[SAFE_OFFSET(99)]
    AS approx_p99
FROM classified
GROUP BY event_name, parameter_key, storage_type
ORDER BY event_name, parameter_key, storage_type;

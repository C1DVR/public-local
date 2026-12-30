SELECT
    COLUMN_NAME,
    MAX(CASE WHEN TABLE_NAME = 't_eve_mvt'
        THEN DATA_TYPE END) AS t_eve_mvt,
    MAX(CASE WHEN TABLE_NAME = 't_eve_mvtcont'
        THEN DATA_TYPE END) AS t_eve_mvtcont
FROM INFORMATION_SCHEMA."COLUMNS"
WHERE TABLE_SCHEMA =
    'FINDO_COS_DATA_PROD.bu002i012044.data.exposition_layer.reporting_layer'
AND TABLE_NAME IN ('t_eve_mvt', 't_eve_mvtcont')
GROUP BY COLUMN_NAME
ORDER BY COLUMN_NAME;



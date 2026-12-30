SELECT
    COUNT(*) AS num_records,
    MIN(dat_comp) AS min_dat_comp,
    MAX(dat_comp) AS max_dat_comp,
    MAX(dat_ev) AS max_dat_ev
FROM "FINDO_COS_DATA_PROD"."bu002i012044"."data"."exposition_layer"."reporting_layer"."t_eve_mvt";

SELECT
    COUNT(*) AS num_records,
    MIN(dat_comp) AS min_dat_comp,
    MAX(dat_comp) AS max_dat_comp,
    MAX(dat_ev) AS max_dat_ev
FROM "FINDO_COS_DATA_PROD"."bu002i012044"."data"."exposition_layer"."reporting_layer"."t_eve_mvtcont";



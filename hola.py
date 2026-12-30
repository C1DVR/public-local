INSERT OVERWRITE TABLE hist_db.t_ctr_cqs_atc
PARTITION (dat_snps)
SELECT
    *,
    concat(substr('__dat_comp__', 1, 8), '01') AS dat_snps
FROM curr_risk_db_prod.t_ctr_cqs_atc;


INSERT OVERWRITE TABLE hist_db.t_ctr_cqs_rtd
PARTITION (dat_snps)
SELECT
    *,
    concat(substr('__dat_comp__', 1, 8), '01') AS dat_snps
FROM curr_risk_db_prod.t_ctr_cqs_rtd;
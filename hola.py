SELECT
    name_process,
    dat_comp,
    status,
    num_rows,
    dat_elab
FROM dlk_monit_proc
WHERE name_process IN (
    'history.t_eve_carper_snps',
    'history.t_eve_sosp_snps',
    'history.t_eve_azz_snps',
    'history.t_ctr_cqs_atc_snps'
)
AND dat_comp = '20261130'
ORDER BY name_process, dat_elab DESC;
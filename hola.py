Hi Fabrizio,

I’ve tested all 32 snapshot TaskGroups and identified 8 with execution issues. I’ve also cross-checked the three anagrafica files and the related conformed-to-reporting SQL queries.

Below is a summary of the issues, proposed fixes and open points to discuss.

1. Missing SQL queries

* t_ctr_cqs_atc_snps
* t_ctr_cqs_rtd_snps

Both fail with a NoSuchKey exception when retrieving the SQL file from the technical bucket. I’ve already requested the missing queries.

2. Reporting anagrafica inconsistencies

I’ve identified the following candidate changes in dlk_anagrafica_reporting_etl.csv:

* t_eve_carper: The current producer, conformed.t_eve_carper, is not registered in the ETL anagrafica. I would replace it with conformed.t_eve_carper_gior. Should we also include the UNAT producer? Its SQL only writes to t_ctr_carper, and there is also a naming discrepancy between the SQL filename and the registered ETL flow.
* t_eve_tsm_ctx: The reporting entry is missing. The three potential producers are conformed.t_eve_tsm_ctx, conformed.t_eve_tsm_ctx2 and conformed.t_eve_tsm_ctx_prime. All three SQL queries write to t_eve and t_eve_ctr with cod_ev = 5. Should the snapshot wait for all three producers, considering their different scheduling dates?
* t_eve_usc_ctx: The reporting entry is missing. I would add:
    t_eve_usc_ctx,true,[conformed.t_eve_usc_ctx]
* t_eve_mvtcont: The reporting entry is missing. I’ve confirmed that t_eve_mvt.sql writes to t_eve_mvtcont in reporting, so I would add:
    t_eve_mvtcont,true,[conformed.t_eve_mvt]
* t_eve_cp: I would add the following logical reporting dependency:
    t_eve_cp,true,[conformed.t_eve_cp]

3. Missing snapshot anagrafica entries

The following two snapshots are defined in the DAG but missing from dlk_anagrafica_riskdb_snapshot.csv.

My proposed configurations are:

* t_eve_mvtcont_snps,true,MONTHLY,,[-1],,[reporting.t_eve_mvtcont]
* t_eve_cp_snps,true,MONTHLY,,[-1],,[reporting.t_eve_cp]

Could you confirm whether any additional DefaultBox pivot dependencies are required for these two snapshots?

4. Upstream ETL failure

* t_clt_crif_crt_snps

The scheduling mechanism correctly resolves the expected upstream dat_comp to 20261112, since t_clt_crif_crt is scheduled on the 12th of each month. However, the corresponding ETL execution is in ERROR status, so we need to investigate that failure.

5. Additional SQL check

In t_eve_cp.sql, the INSERT into t_eve_ctr filters cod_ev values 44, 45 and 46, while the INSERT into t_eve does not apply the same filter. Could you confirm whether this is intentional?

I’d like to validate these open points with you before deploying the configuration fixes and rerunning the affected snapshots.

Thanks!
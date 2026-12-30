Hi Alberto! 🙂

Just a quick update on the RiskDB snapshot process. I’ve addressed 6 out of the 8 identified issues so far.

Changes implemented:

* CQS ATC / RTD: Added both missing SQL files using the AS-IS logic you shared.
* EVE CARPER: Corrected the reporting dependency to use conformed.t_eve_carper_gior.
* EVE USC CTX: Added the missing reporting configuration.
* EVE CP: Added the missing reporting and snapshot configurations.
* CLT CRIF CRT: Resolved the upstream dependency issue.

Remaining issues and points to clarify:

1. EVE TSM CTX

Should the snapshot depend on all three producers (t_eve_tsm_ctx, t_eve_tsm_ctx2 and t_eve_tsm_ctx_prime), or only on the month-end execution?

I’ve also noticed that the three reporting queries read from the same conformed table. Is this expected?

2. EVE MVTCONT

The reporting query populates t_eve_mvtcont, while the snapshot reads from t_eve_mvt and t_eve.

I’ve checked both tables in Dremio PROD:

* t_eve_mvt: 8.16M records, with dat_comp between December 1st and December 11th.
* t_eve_mvtcont: 191K records, with dat_comp equal to November 11th.

Both tables exist, but they have different data types and date ranges.

Could you confirm the relationship between these tables, which process populates t_eve_mvt, and which producer generates events 17–29 in t_eve? Also, is the November data already historified or should it still be available in reporting?

3. Additional functional validations

* For EVE CP, is it intentional that the reporting INSERT into t_eve does not filter cod_ev values 44, 45 and 46, while the INSERT into t_eve_ctr does?
* Do the EVE CP and EVE MVTCONT snapshots require any additional DefaultBox dependencies?
* For the November snapshot, can we confirm that the logical execution date is December 1st, dat_comp is November 30th and dat_snps is November 1st?

Once we clarify these points, we should be able to finalize the remaining corrections and proceed with the deployment and validation of the affected snapshots.

Thanks for your help!


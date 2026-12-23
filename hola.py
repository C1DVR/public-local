table_name,layer,periodicity,is_disabled,retention
t_ctr_cc_maxi,conformed,12345,false,2
t_clt,conformed,123456,false,2
t_clt_codclt_decifr,conformed,6,false,2
t_ctr_amm,conformed,12345,false,2
t_ctr_amm_prec,conformed,12345,false,2
t_ctr_amm_curr,conformed,12345,false,2
t_ctr_amm_rip,conformed,12345,false,2
t_ctr_bf5,conformed,12345,false,2
t_ctr_can_rsch,conformed,12345,false,2
t_ctr_cp,conformed,12345,false,2
t_ctr_cc,conformed,12345,false,2
t_ctr_df,conformed,12345,false,2
t_ctr_ctx,conformed,12345,false,2
t_sup,conformed,1234567,false,2
t_ctr_lea,conformed,12345,false,2
t_ctr_lea_rtd,conformed,1234567,false,2
t_eve_azz,conformed,12345,false,2
t_eve_sosp,conformed,12345,false,2
t_eve_fincppr,conformed,12345,false,2
t_eve_mvtcont,conformed,12345,false,2
t_eve_carper,conformed,12345,false,2
t_eve_var_pos,conformed,12345,false,2
t_eve_rip,conformed,12345,false,2
t_eve_riacq,conformed,12345,false,2
t_eve_cp_jkr,conformed,12345,false,2
t_sup_rel_df_vdr,conformed,1234567,false,2
t_sup_rel_clt_pers,conformed,1234567,false,2
t_org_age,conformed,12345,false,2
t_ctr_bf5_sin,conformed,12345,false,2
t_ctr_bf5_ant,conformed,12345,false,2
t_ctr_cqs_atc,conformed,12345,false,2
t_ctr_cqs_rtd,conformed,1234567,false,2
t_ctr_df_rtd,conformed,1234567,false,2
t_eve_tsm_ctx,conformed,12345,false,2
t_eve_usc_ctx,conformed,12345,false,2
t_eve_cp,conformed,12345,false,2
t_ctr_cp_alt,conformed,12345,false,2
t_sup_codndg_decifr,conformed,1234567,false,2
t_ctr_codpra_decifr,conformed,1234567,false,2
t_clt,reporting,123456,false,4
t_ctr_amm,reporting,12345,false,4
t_ctr_amm_lea,reporting,12345,false,4
t_ctr_bf5_ant,reporting,12345,false,4
t_ctr_bf5,reporting,12345,false,4
t_ctr_bf5_sin,reporting,12345,false,4
t_ctr_can_rsch,reporting,12345,false,4
t_ctr_carper,reporting,12345,false,4
t_ctr_cc,reporting,12345,false,4
t_ctr_cc_maxi,reporting,12345,false,4
t_ctr_cp,reporting,12345,false,4
t_ctr_cqs_atc,reporting,1234567,false,4
t_ctr_cqs_rtd,reporting,1234567,false,4
t_ctr_ctx,reporting,12345,false,4
t_ctr_df,reporting,12345,false,4
t_ctr_df_rtd,reporting,12345,false,4
t_ctr_fincppr,reporting,12345,false,4
t_ctr_lea,reporting,12345,false,4
t_ctr_lea_rtd,reporting,1234567,false,4
t_eve_ctr,reporting,12345,false,4
t_eve_fincppr,reporting,12345,false,12
t_eve_mvt,reporting,12345,false,4
t_eve_mvtcont,reporting,12345,false,4
t_org_age,reporting,12345,false,4
t_sup,reporting,1234567,false,4
t_sup_rel_clt_pers,reporting,1234567,false,4
t_sup_rel_df_vdr,reporting,1234567,false,4
t_sup_codndg_decifr,reporting,1234567,false,2
t_ctr_codpra_decifr,reporting,1234567,false,2


t_sup_codndg_decifr,conformed,1234567,false,2
t_ctr_codpra_decifr,conformed,1234567,false,2
t_sup_codndg_decifr,reporting,1234567,false,2
t_ctr_codpra_decifr,reporting,1234567,false,2

Hi Alberto, I prepared the full PROD backup configuration using the current AS-IS configuration for Conformed and Curr Risk/Reporting.

I also added t_sup_codndg_decifr and t_ctr_codpra_decifr, since they are already available in PROD but I could not find them in the AS-IS lists you shared. For now, I used the previous temporary configuration for them (periodicity=1234567, retention=2).

Could you please confirm the correct periodicity and retention values for these two tables?

We should also review whether the list is complete and add the DefaultBox tables/configuration, since they are not included in the current AS-IS files.
2. EVE MVTCONT

The current reporting query populates t_eve_mvtcont, while the snapshot reads from t_eve_mvt and t_eve.

I’ve checked both tables in Dremio PROD and confirmed that they exist, but have different data types and date ranges.

Should the snapshot use t_eve_mvtcont instead, or is the current snapshot query correct?

If the current query is correct, could anyone confirm which producers populate t_eve_mvt and t_eve (events 17–29), so we can configure the correct snapshot dependencies?
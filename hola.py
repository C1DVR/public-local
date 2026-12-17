kubectl run curl-test \
  --image=fr2.icr.io/ap27661-hprd/spark-bnpp:3.4-4.1 \
  --restart=Never \
  --command -- sleep 3600

kubectl get secret secret-hdfs-site-ap91055 \
  -n <namespace-prod> \
  -o jsonpath='{.data.hdfs-site\.xml}' \
  | base64 -d \
  | grep -oE '<name>[^<]+</name>' \
  | grep hive
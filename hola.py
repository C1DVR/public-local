(flow_name="([^"]+)",\s*)cluster_settings=DEFAULT_SPARK_CLUSTER_SETTINGS,

$1cluster_settings=_get_spark_cluster_settings("$2"),
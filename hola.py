# Deployed Spark JARs, keyed by logical job name.
# Each artifact has its own versioned directory.
# Active versions are managed through the Airflow
# variable AP91055_jar_versions.

TECH_JARS = {
    "raw_to_conformed": f"{CODE_APP}/riskdb-etl/raw_to_conformed/{JAR_VERSIONS['raw_to_conformed']}/raw_to_conformed.jar",
    "query_engine": f"{CODE_APP}/riskdb-etl/query-engine/{JAR_VERSIONS['query_engine']}/query-engine.jar",
    "defaultbox_pivot": f"{CODE_APP}/defaultbox-etl/defaultbox-pivot/{JAR_VERSIONS['defaultbox_pivot']}/defaultbox-pivot.jar",
    "defaultbox_cqs": f"{CODE_APP}/defaultbox-etl/defaultbox-cqs/{JAR_VERSIONS['defaultbox_cqs']}/defaultbox-cqs.jar",
    "calceng_score": f"{CODE_APP}/calceng-etl/calceng-score/{JAR_VERSIONS['calceng_score']}/calceng-score.jar"
}

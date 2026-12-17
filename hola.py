# Deployed Spark JARs, keyed by logical job name.
# Active versions are managed through the Airflow
# variable AP91055_jar_versions.

TECH_JARS = {
    "raw_to_conformed": f"{CODE_APP}/{JAR_VERSIONS['raw_to_conformed']}-riskdb-etl/raw_to_conformed.jar",
    "query_engine": f"{CODE_APP}/{JAR_VERSIONS['query_engine']}-riskdb-etl/query-engine.jar",
    "defaultbox_pivot": f"{CODE_APP}/{JAR_VERSIONS['defaultbox_pivot']}-defaultbox-etl/defaultbox-pivot.jar",
    "defaultbox_cqs": f"{CODE_APP}/{JAR_VERSIONS['defaultbox_cqs']}-defaultbox-etl/defaultbox-cqs.jar",
    "calceng_score": f"{CODE_APP}/{JAR_VERSIONS['calceng_score']}-calceng-etl/calceng-score.jar",
    "hive_migration": f"{CODE_APP}/{JAR_VERSIONS['hive_migration']}-hive-migration/hive-migration.jar"
}

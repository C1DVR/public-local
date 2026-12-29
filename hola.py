# Default Spark sizing for snapshot flows.
DEFAULT_SPARK_CLUSTER_SETTINGS = {
    "DRIVER_CORES": "1",
    "DRIVER_MEMORY": "8g",
    "NUM_EXECUTORS": "2",
    "EXECUTORS_CORE": "1",
    "EXECUTORS_MEMORY": "8g",
    "DYNAMIC_ALLOCATION": "false",
    "DA_MIN_EXECUTORS": "1",
    "DA_INITIAL_EXECUTORS": "1",
    "DA_MAX_EXECUTORS": "2",
    "MEMORY_OVERHEAD_FACTOR": "0.1"
}

_logger = logging.getLogger(__name__)


def _load_flow_spark_settings() -> dict:
    try:
        raw = Variable.get(
            "AP91055_DAG_snapshot_RISK_DB_spark_config",
            default_var=None,
            deserialize_json=True,
        )
    except Exception as exc:
        _logger.warning(
            "Unable to read snapshot Spark configuration: %s. "
            "Using DEFAULT_SPARK_CLUSTER_SETTINGS.",
            exc,
        )
        return {}

    if raw is None:
        return {}

    if not isinstance(raw, dict):
        _logger.warning(
            "Invalid snapshot Spark configuration. "
            "Using DEFAULT_SPARK_CLUSTER_SETTINGS."
        )
        return {}

    return raw


_FLOW_SPARK_SETTINGS = _load_flow_spark_settings()


def _get_spark_cluster_settings(flow_name: str) -> dict:
    settings = _FLOW_SPARK_SETTINGS.get(flow_name, {})

    if not isinstance(settings, dict):
        _logger.warning(
            "Invalid Spark settings for flow %s.",
            flow_name,
        )
        settings = {}

    return {
        **DEFAULT_SPARK_CLUSTER_SETTINGS,
        **settings
    }
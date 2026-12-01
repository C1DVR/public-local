from datetime import date
from dataclasses import asdict, is_dataclass

from airflow.operators.python import PythonOperator
from airflow.utils.task_group import TaskGroup

from shared.config.config import (
    COS_DATA_BUCKET,
    COS_TECH_BUCKET,
    BACKUP_CONFIG_PATH,
    get_logger,
)

from shared.utils.utils import PathBuilder

from shared.utils.backup_config_utils import (
    load_backup_config,
    select_due_backups,
)

from shared.utils.backup_service import (
    backup_table,
    retention_table,
)

logger = get_logger(__name__)
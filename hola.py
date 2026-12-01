from datetime import datetime, timedelta
import os
import sys

from airflow import DAG


_dags_dir = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

if _dags_dir not in sys.path:
    sys.path.insert(0, _dags_dir)


from taskgroups.tg_backup import (
    create_backup_taskgroup,
)


DEFAULT_ARGS = {
    "owner": "data-engineering",
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}


with DAG(
    dag_id="backup",
    default_args=DEFAULT_ARGS,
    description="Scheduled COS backup",
    schedule=None,
    start_date=datetime(2026, 11, 1),
    catchup=False,
    max_active_runs=1,
    tags=["backup", "cos"],
) as dag:

    backup_conformed = create_backup_taskgroup(
        layer="conformed",
        group_id="tg_backup_conformed",
    )

    backup_reporting = create_backup_taskgroup(
        layer="reporting",
        group_id="tg_backup_reporting",
    )
def create_backup_taskgroup(
    layer: str,
    group_id: str,
):

    with TaskGroup(group_id=group_id) as tg:

        load_config_task = PythonOperator(
            task_id="load_config",
            python_callable=load_config,
            op_kwargs={
                "layer": layer,
            },
        )

        backup_task = PythonOperator(
            task_id="execute_backups",
            python_callable=execute_backups,
            op_kwargs={
                "config_task_id": load_config_task.task_id,
            },
        )

        retention_task = PythonOperator(
            task_id="apply_retention",
            python_callable=execute_retention,
            op_kwargs={
                "config_task_id": load_config_task.task_id,
            },
        )

        load_config_task >> backup_task >> retention_task

    return tg
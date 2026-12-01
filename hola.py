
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
        )

        retention_task = PythonOperator(
            task_id="apply_retention",
            python_callable=execute_retention,
        )

        load_config_task >> backup_task >> retention_task

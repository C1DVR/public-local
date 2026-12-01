
def execute_backups(**context):

    payload = context["ti"].xcom_pull(
        task_ids="load_config"
    )

    if payload is None:
        raise ValueError("Backup configuration not found")

    reference_date = date.fromisoformat(
        payload["reference_date"]
    )

    dry_run = payload["dry_run"]
    layer = payload["layer"]

    paths = PathBuilder()

    results = []

    for config in payload["due_backups"]:

        result = backup_table(
            paths=paths,
            layer=config["layer"],
            table_name=config["table_name"],
            reference_date=reference_date,
            dry_run=dry_run,
        )

        results.append(result)

    logger.info(
        "Backup phase completed | layer=%s | "
        "tables=%s | dry_run=%s",
        layer,
        len(results),
        dry_run,
    )

    return results



def execute_retention(**context):

    payload = context["ti"].xcom_pull(
        task_ids="load_config"
    )

    if payload is None:
        raise ValueError("Backup configuration not found")

    reference_date = date.fromisoformat(
        payload["reference_date"]
    )

    dry_run = payload["retention_dry_run"]
    layer = payload["layer"]

    paths = PathBuilder()

    results = []

    for config in payload["configs"]:

        result = retention_table(
            paths=paths,
            layer=config["layer"],
            table_name=config["table_name"],
            reference_date=reference_date,
            retention=config["retention"],
            dry_run=dry_run,
        )

        results.append(result)

    logger.info(
        "Retention phase completed | layer=%s | "
        "tables=%s | dry_run=%s",
        layer,
        len(results),
        dry_run,
    )

    return results


    retention_results = []

    for config in configs:

        if config.layer != layer:
            continue

        retention_result = retention_table(
            paths=paths,
            layer=config.layer,
            table_name=config.table_name,
            reference_date=reference_date,
            retention=config.retention,
            dry_run=retention_dry_run,
        )

        retention_results.append(retention_result)

    logger.info(
        "Retention completed | layer=%s | tables=%s",
        layer,
        len(retention_results),
    )

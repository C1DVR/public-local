
def retention_table(
    paths: PathBuilder,
    layer: str,
    table_name: str,
    reference_date: date,
    retention: int,
    dry_run: bool = True,
) -> dict:
    """Apply retention policy to a backup table."""

    logger.info(
        "Applying retention | table=%s | layer=%s "
        "| retention=%s months | dry_run=%s",
        table_name,
        layer,
        retention,
        dry_run,
    )

    if retention <= 0:
        raise ValueError(
            f"Invalid retention for {table_name}: {retention}"
        )

    result = apply_backup_retention(
        client=cos_data,
        paths=paths,
        layer=layer,
        table_name=table_name,
        reference_date=reference_date,
        retention=retention,
        dry_run=dry_run,
    )

    logger.info(
        "Retention completed | table=%s | result=%s",
        table_name,
        result,
    )

    return result

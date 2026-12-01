
def load_config(layer: str, **context):

    dag_run = context.get("dag_run")
    conf = (dag_run.conf or {}) if dag_run else {}

    dry_run = conf.get("dry_run", True)

    retention_dry_run = conf.get(
        "retention_dry_run", True
    )

    if not isinstance(dry_run, bool):
        raise ValueError("dry_run must be a boolean")

    if not isinstance(retention_dry_run, bool):
        raise ValueError(
            "retention_dry_run must be a boolean"
        )

    if dry_run and not retention_dry_run:
        raise ValueError(
            "Real retention is not allowed "
            "during backup simulation"
        )

    reference_date = context["logical_date"].date()

    if "reference_date" in conf:
        reference_date = date.fromisoformat(
            conf["reference_date"]
        )

    configs = load_backup_config(
        csv_key=BACKUP_CONFIG_PATH,
    )

    layer_configs = [
        config for config in configs
        if config.layer == layer
    ]

    due_backups = select_due_backups(
        configs=layer_configs,
        reference_date=reference_date,
        layers=(layer,),
    )

    def serialize(config):
        if is_dataclass(config):
            return asdict(config)

        return {
            "layer": config.layer,
            "table_name": config.table_name,
            "retention": config.retention,
        }

    logger.info(
        "Configuration loaded | layer=%s | "
        "tables=%s | due_backups=%s",
        layer,
        len(layer_configs),
        len(due_backups),
    )

    return {
        "layer": layer,
        "reference_date": reference_date.isoformat(),
        "dry_run": dry_run,
        "retention_dry_run": retention_dry_run,
        "configs": [
            serialize(c) for c in layer_configs
        ],
        "due_backups": [
            serialize(c) for c in due_backups
        ],
    }

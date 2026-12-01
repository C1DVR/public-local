    return {
        "layer": layer,
        "reference_date": reference_date.isoformat(),
        "dry_run": dry_run,
        "retention_dry_run": retention_dry_run,
        "configs": [
            asdict(config)
            for config in layer_configs
        ],
        "due_backups": [
            asdict(config)
            for config in due_backups
        ],
    }
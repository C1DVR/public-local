
if layer not in ("conformed", "reporting"):
    raise ValueError(
        f"Unsupported retention layer: {layer}"
    )

if type(retention) is not int or retention <= 0:
    raise ValueError(
        f"Invalid retention value: {retention}"
    )

if not isinstance(dry_run, bool):
    raise ValueError(
        "Retention dry_run must be a boolean"
    )

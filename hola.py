
def cleanup_incomplete_backup(
    client,
    bucket: str,
    target_prefix: str,
) -> int:
    """Remove objects from an owned incomplete backup."""

    import re
    from datetime import datetime

    prefix = target_prefix.rstrip("/") + "/"

    pattern = (
        r"data/(bkp_conformed_layer|bkp_reporting_layer)/"
        r"[^/]+/dat_comp_bkp=(\d{8})/"
    )

    match = re.fullmatch(pattern, prefix)

    if not match:
        raise ValueError(
            f"Unsafe backup prefix: {prefix}"
        )

    datetime.strptime(match.group(2), "%Y%m%d")

    objects = list_backup_objects(
        client,
        bucket,
        prefix,
    )

    keys = {obj["Key"] for obj in objects}

    success_marker = prefix + "_SUCCESS"
    progress_marker = prefix + "_BACKUP_IN_PROGRESS"

    if success_marker in keys:
        raise ValueError(
            "Cannot delete a completed backup"
        )

    if progress_marker not in keys:
        raise ValueError(
            "Backup ownership cannot be verified"
        )

    data_keys = [
        key for key in keys
        if key != progress_marker
    ]

    for key in data_keys:
        if not key.startswith(prefix):
            raise ValueError(
                f"Unsafe object key: {key}"
            )

    deleted = 0

    for offset in range(0, len(data_keys), 1000):

        batch = data_keys[offset:offset + 1000]

        response = client.delete_objects(
            Bucket=bucket,
            Delete={
                "Objects": [
                    {"Key": key} for key in batch
                ],
                "Quiet": False,
            },
        )

        if response.get("Errors"):
            raise RuntimeError(
                f"Backup cleanup failed: "
                f"{response['Errors']}"
            )

        deleted += len(response.get("Deleted", []))

    remaining = list_backup_objects(
        client,
        bucket,
        prefix,
    )

    if any(
        obj["Key"] != progress_marker
        for obj in remaining
    ):
        raise RuntimeError(
            "Incomplete backup cleanup failed"
        )

    return deleted

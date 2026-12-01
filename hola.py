
    if not dry_run:

        source_marker = source_prefix.rstrip("/") + "/_SUCCESS"
        target_marker = target_prefix.rstrip("/") + "/_SUCCESS"

        source_keys = {obj["Key"] for obj in objects}

        if source_marker not in source_keys:
            raise ValueError(
                f"Source snapshot is not complete: {source_path}"
            )

        existing_objects = list_backup_objects(
            cos_data,
            target_bucket,
            target_prefix,
        )

        if existing_objects:
            raise ValueError(
                f"Backup destination is not empty: {target_path}"
            )

        logger.info("Starting physical backup")

        source_state = {
            obj["Key"]: (
                obj["Size"],
                obj.get("ETag"),
                obj.get("LastModified"),
            )
            for obj in objects
        }

        copied_objects = 0
        copied_bytes = 0

        for obj in objects:

            source_key = obj["Key"]

            if source_key == source_marker:
                continue

            relative_key = source_key[
                len(source_prefix.rstrip("/") + "/"):
            ]

            target_key = (
                target_prefix.rstrip("/") + "/" + relative_key
            )

            cos_data.copy(
                {
                    "Bucket": source_bucket,
                    "Key": source_key,
                },
                target_bucket,
                target_key,
            )

            metadata = cos_data.head_object(
                Bucket=target_bucket,
                Key=target_key,
            )

            if metadata["ContentLength"] != obj["Size"]:
                raise ValueError(
                    f"Size mismatch for {target_key}"
                )

            copied_objects += 1
            copied_bytes += obj["Size"]

        current_objects = list_backup_objects(
            cos_data,
            source_bucket,
            source_prefix,
        )

        current_state = {
            obj["Key"]: (
                obj["Size"],
                obj.get("ETag"),
                obj.get("LastModified"),
            )
            for obj in current_objects
        }

        if source_state != current_state:
            raise ValueError(
                "Source snapshot changed during backup"
            )

        cos_data.put_object(
            Bucket=target_bucket,
            Key=target_marker,
            Body=b"",
        )

        result["copied_objects"] = copied_objects
        result["copied_bytes"] = copied_bytes
        result["status"] = "success"

        logger.info(
            "Backup completed | objects=%s | bytes=%s",
            copied_objects,
            copied_bytes,
        )

    return result

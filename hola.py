
        existing_objects = list_backup_objects(
            cos_data,
            target_bucket,
            target_prefix,
        )

        if existing_objects:

            existing_keys = {
                obj["Key"] for obj in existing_objects
            }

            if target_marker in existing_keys:

                logger.info(
                    "Backup already completed: %s",
                    target_path,
                )

                result["status"] = "already_exists"
                result["copied_objects"] = 0
                result["copied_bytes"] = 0

                return result

            raise ValueError(
                f"Incomplete backup detected: {target_path}"
            )


            logger.warning(
                "Incomplete backup detected: %s",
                target_path,
            )

            deleted_objects = cleanup_incomplete_backup(
                client=cos_data,
                bucket=target_bucket,
                target_prefix=target_prefix,
            )

            logger.info(
                "Incomplete backup cleaned | objects=%s",
                deleted_objects,
            )


def is_backup_due(
    config: BackupConfig,
    reference_date: date,
) -> bool:
    """
    Check whether a backup is due.

    Weekly:
        12345 -> Monday-Friday
        6 -> Saturday

    Monthly:
        M:1 -> 1st day of the month
        M:1;15 -> 1st and 15th
    """

    if config.is_disabled:
        return False

    periodicity = config.periodicity.strip()

    if periodicity.upper().startswith("M:"):
        monthly_days = {
            int(value.strip())
            for value in periodicity[2:].split(";")
        }

        return reference_date.day in monthly_days

    weekday = str(reference_date.isoweekday())

    return weekday in periodicity
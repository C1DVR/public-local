
def validate_backup_partition_prefix(prefix: str):

    pattern = (
        r"^data/"
        r"(bkp_conformed_layer|bkp_reporting_layer)/"
        r"[a-zA-Z0-9_]+/"
        r"dat_comp_bkp=(\d{8})/$"
    )

    match = re.fullmatch(pattern, prefix)

    if not match:
        raise ValueError(
            f"Unsafe backup partition prefix: {prefix}"
        )

    datetime.strptime(match.group(2), "%Y%m%d")

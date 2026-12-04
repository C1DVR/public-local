if not periodicity:
    raise ValueError(
        f"Empty periodicity at line {line_number}"
    )

if periodicity.upper().startswith("M:"):
    monthly_values = periodicity[2:].split(";")

    if (
        not monthly_values
        or any(
            not value.strip().isdigit()
            for value in monthly_values
        )
    ):
        raise ValueError(
            f"Invalid monthly periodicity "
            f"at line {line_number}: {periodicity}"
        )

    monthly_days = [
        int(value.strip())
        for value in monthly_values
    ]

    if any(
        day < 1 or day > 31
        for day in monthly_days
    ):
        raise ValueError(
            f"Monthly periodicity days must be "
            f"between 1 and 31 at line {line_number}"
        )

else:
    if any(
        c not in "1234567"
        for c in periodicity
    ):
        raise ValueError(
            f"Invalid weekly periodicity "
            f"at line {line_number}: {periodicity}"
        )
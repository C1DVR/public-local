reference_date = context["logical_date"].date()

dat_comp = conf.get("dat_comp")

if dat_comp is not None:
    reference_date = datetime.strptime(
        str(dat_comp), "%Y%m%d"
    ).date()

elif "reference_date" in conf:
    reference_date = date.fromisoformat(
        conf["reference_date"]
    )
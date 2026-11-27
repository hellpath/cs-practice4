def csv_to_records(text: str) -> list[dict]:
    lines = [ln for ln in text.splitlines() if ln.strip()]

    if not lines:
        return []

    header = [h.strip() for h in lines[0].split(",")]
    records = []

    for ln in lines[1:]:
        values = [v.strip() for v in ln.split(",")]
        values += [""] * (len(header) - len(values))
        records.append(dict(zip(header, values)))

    return records
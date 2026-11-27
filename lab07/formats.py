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


def _is_digits(s: str) -> bool:
    return s != "" and all(c in "0123456789" for c in s)


def _convert(value: str):
    low = value.lower()
    if low in ("true", "yes"):
        return True
    if low in ("false", "no"):
        return False

    body = value[1:] if value[:1] in ("+", "-") else value

    if _is_digits(body):
        return int(value)

    if body.count(".") == 1:
        left, right = body.split(".")
        if _is_digits(left) and _is_digits(right):
            return float(value)

    return value


def parse_settings(lines: list[str]) -> dict:
    result = {}
    current_list = None

    for raw in lines:
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue

        if line == "-" or line.startswith("- "):
            if current_list is not None:
                current_list.append(_convert(line[1:].strip()))
            continue

        if ":" not in line:
            continue

        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()

        if value == "":
            current_list = []
            result[key] = current_list
        else:
            current_list = None
            result[key] = _convert(value)

    return result
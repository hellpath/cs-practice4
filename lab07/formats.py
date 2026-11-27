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

    fixed = body.replace(",", ".")
    if fixed.count(".") == 1:
        left, right = fixed.split(".")
        if _is_digits(left) and _is_digits(right):
            return float(value.replace(",", "."))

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


def merge_by_key(rows: list[dict], extra: dict, key: str = "id") -> list[dict]:
    merged = []
    for row in rows:
        info = extra.get(row.get(key))
        if info is None:
            merged.append(dict(row))
        else:
            item = dict(info)
            item.update(row)
            merged.append(item)
    return merged


def _json_str(s: str) -> str:
    escapes = {'"': '\\"', "\\": "\\\\", "\n": "\\n", "\r": "\\r",
               "\t": "\\t", "\b": "\\b", "\f": "\\f"}
    out = []
    for ch in s:
        if ch in escapes:
            out.append(escapes[ch])
        elif ord(ch) < 0x20:
            out.append("\\u%04x" % ord(ch))
        else:
            out.append(ch)
    return '"' + "".join(out) + '"'


def _json_dump(value, level: int) -> str:
    inner = "  " * (level + 1)
    outer = "  " * level
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return repr(value)
    if isinstance(value, str):
        return _json_str(value)
    if isinstance(value, dict):
        if not value:
            return "{}"
        parts = [inner + _json_str(str(k)) + ": " + _json_dump(value[k], level + 1)
                 for k in sorted(value, key=str)]
        return "{\n" + ",\n".join(parts) + "\n" + outer + "}"
    if isinstance(value, (list, tuple)):
        if not value:
            return "[]"
        parts = [inner + _json_dump(v, level + 1) for v in value]
        return "[\n" + ",\n".join(parts) + "\n" + outer + "]"

    return _json_str(str(value))


def records_to_json(records: list[dict]) -> str:
    return _json_dump(records, 0)
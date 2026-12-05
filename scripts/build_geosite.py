import argparse
from pathlib import Path


IRAN_CATEGORIES = ("IR", "CATEGORY-IR", "IR-DOMAINS", "SANCTIONED")


def read_varint(data, position):
    value = 0
    for shift in range(0, 64, 7):
        if position == len(data):
            raise ValueError("truncated varint")
        byte = data[position]
        position += 1
        if shift == 63 and byte > 1:
            break
        value |= (byte & 127) << shift
        if byte < 128:
            return value, position
    raise ValueError("invalid varint")


def fields(data):
    # GeoSiteList entries and GeoSite country codes are length-delimited fields.
    position = 0
    while position < len(data):
        start = position
        tag, position = read_varint(data, position)
        number, wire_type = divmod(tag, 8)
        if not number or wire_type != 2:
            raise ValueError(f"unexpected field tag {tag}")
        size, position = read_varint(data, position)
        end = position + size
        if end > len(data):
            raise ValueError("truncated field")
        yield number, data[position:end], data[start:end]
        position = end


def site_entries(path):
    try:
        for number, payload, encoded in fields(memoryview(path.read_bytes())):
            if number != 1:
                continue
            code = next((bytes(value) for field, value, _ in fields(payload) if field == 1), b"")
            if not code:
                raise ValueError("GeoSite entry has no country code")
            yield code.decode("ascii").upper(), encoded
    except ValueError as error:
        raise ValueError(f"{path}: {error}") from error


def build(compact, full, output):
    categories = dict(site_entries(compact))
    for code in IRAN_CATEGORIES:
        if code not in categories:
            raise ValueError(f"{compact}: missing category {code}")

    # Mihomo validates GeoSite.dat by loading CN. Keep the original protobuf
    # entries so rule types and attributes survive without re-encoding.
    if "CN" not in categories:
        cn = next((entry for code, entry in site_entries(full) if code == "CN"), None)
        if cn is None:
            raise ValueError(f"{full}: missing category CN")
        categories["CN"] = cn

    output.write_bytes(b"".join(categories.values()))


def main():
    parser = argparse.ArgumentParser(description="Build an Iran GeoSite bundle compatible with Mihomo")
    parser.add_argument("compact", type=Path)
    parser.add_argument("full", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        build(args.compact, args.full, args.output)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()

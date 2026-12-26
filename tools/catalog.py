"""Verify the offline catalog or unpack its editable data. Only the standard library is used."""
import argparse
import base64
import collections
import gzip
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
ENTRY = ROOT / "index.html"
PAYLOAD = re.compile(rb'(<script id="data" type="application/gzip\+base64">)([A-Za-z0-9+/=]+)(</script>)')


def verify(db):
    rows = db["cat"]
    ids = [a["id"] for a in rows]
    if not ids or len(set(ids)) != len(ids) or set(ids) != set(db["demos"]):
        raise ValueError("Catalog IDs must be unique and match the demo dictionary")
    if set(db["locale"]) != {"en", "es", "fr", "de"}:
        raise ValueError("Unexpected language set")
    for lang, pack in db["locale"].items():
        if len(pack["items"]) != len(rows):
            raise ValueError(f"Wrong number of translations for {lang}")
        for row, pair in zip(rows, pack["items"]):
            if len(pair) != 2 or not all(isinstance(v, str) and v.strip() for v in pair):
                raise ValueError(f"Incomplete translation for {lang} / {row['id']}")
            if row["category"] not in pack["labels"]:
                raise ValueError(f"Missing category for {lang} / {row['category']}")
    if len(db["picks"]) != len(rows) or set(db["picks"]) != set(ids):
        raise ValueError("Featured order must contain every item exactly once")
    for a in rows:
        demo = db["demos"][a["id"]]
        for key in ("html", "css", "js"):
            if not isinstance(demo[key], str):
                raise TypeError(f"{a['id']} / {key}")
        if not a["title"] or min(a["w"], a["h"]) <= 0:
            raise ValueError(f"Missing title or dimensions on {a['id']}")
        if a.get("pair") and not (demo.get("cleanJS") and demo.get("cleanTSX")):
            raise ValueError(f"Missing Clean variant on {a['id']}")
    if not db.get("licenses"):
        raise ValueError("Missing third-party notices")
    print(len(ids), "items,", sum(bool(a.get("pair")) for a in rows), "Clean variants")
    print(dict(sorted(collections.Counter(a["kind"] for a in rows).items())))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--unpack", type=Path, metavar="FILE", help="Write the data to a new JSON file")
    group.add_argument("--pack", type=Path, metavar="FILE", help="Replace the embedded data from JSON")
    args = parser.parse_args()
    raw = ENTRY.read_bytes()
    match = PAYLOAD.search(raw)
    if not match or PAYLOAD.search(raw, match.end()):
        raise ValueError("Expected one catalog payload in index.html")
    if args.pack:
        db = json.loads(args.pack.read_bytes())
    else:
        db = json.loads(gzip.decompress(base64.b64decode(match[2], validate=True)))
    verify(db)
    if args.unpack:
        with args.unpack.open("x", encoding="utf-8") as out:
            json.dump(db, out, ensure_ascii=False, indent=2)
    if args.pack:
        data = json.dumps(db, ensure_ascii=False, separators=(",", ":")).encode()
        packed = base64.b64encode(gzip.compress(data, compresslevel=8, mtime=0))
        content = raw[:match.start(2)] + packed + raw[match.end(2):]
        temp = ENTRY.with_suffix(".html.tmp")
        with temp.open("xb") as out:
            out.write(content)
        temp.replace(ENTRY)


if __name__ == "__main__":
    main()

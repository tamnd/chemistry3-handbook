#!/usr/bin/env python3
"""The yields in the patents of 1976 (Open Reaction Database): get the file, and check the numbers of the extract.

usage:
  python fetch.py --check     check the extract, without the network
  python fetch.py FOLDER      get the source (11 MB) into FOLDER, read the yields from it and compare; this needs pyarrow
"""

import csv
import hashlib
import os
import struct
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "ord_dataset-ca811a23e9d44f4f0a65d6456701856e.parquet"
REVISION = "6eab1584f228ef2a814c6a63569cb6c842cea2cb"
URL = f"https://huggingface.co/datasets/open-reaction-database/ord-data/resolve/{REVISION}/data/ca/{NAME}"
EXTRACT = os.path.join(HERE, "extract", "yields.csv")
HEAD = ["row", "product", "printed", "computed"]
# the numbers that the book prints
WANT = {"printed": 2333, "computed": 1854, "both": 569, "printed above 100": 13, "computed above 100": 202, "computed above 200": 32,
        "both within 5": 466, "printed 20 or less": 120, "printed exactly 100": 30}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def fields(b):
    """The numbers and values of the fields of one protocol buffer message."""
    def whole(i):
        out = shift = 0
        while True:
            c = b[i]
            i += 1
            out |= (c & 127) << shift
            shift += 7
            if c < 128:
                return out, i
    i = 0
    while i < len(b):
        tag, i = whole(i)
        kind = tag & 7
        if kind == 0:
            v, i = whole(i)
        elif kind == 2:
            n, i = whole(i)
            v, i = b[i:i + n], i + n
        elif kind == 5:
            v, i = struct.unpack("<f", b[i:i + 4])[0], i + 4
        elif kind == 1:
            v, i = b[i:i + 8], i + 8
        else:
            raise ValueError(f"wire type {kind}")
        yield tag >> 3, v


def get(b, n):
    return [v for k, v in fields(b) if k == n]


def text(v):
    """A yield as short as single precision allows, without a point at the end."""
    return f"{v:.6g}" if v < 1e6 else str(round(v))


def yields(reactions):
    """One row for each product with a yield. Reaction.outcomes is 8, products 3, measurements 3, type 2 (3 is YIELD), details 3, percentage 8."""
    for row, reaction in enumerate(reactions):
        for outcome in get(reaction, 8):
            for j, product in enumerate(get(outcome, 3)):
                found = {}
                for m in get(product, 3):
                    part = get(m, 8)
                    if get(m, 2) == [3] and part and get(part[0], 1):
                        found[get(m, 3)[0].decode()] = text(get(part[0], 1)[0])
                if found:
                    yield [str(row), str(j), found.get("PERCENTYIELD", ""), found.get("CALCULATEDPERCENTYIELD", "")]


def extract():
    with open(EXTRACT, newline="", encoding="utf-8") as f:
        return list(csv.reader(f))


def check():
    head, *rows = extract()
    if head != HEAD:
        fault("the columns are not " + ", ".join(HEAD))
    p = [float(r[2]) for r in rows if r[2]]
    c = [float(r[3]) for r in rows if r[3]]
    both = [(float(r[2]), float(r[3])) for r in rows if r[2] and r[3]]
    have = {"printed": len(p), "computed": len(c), "both": len(both), "printed above 100": sum(x > 100 for x in p),
            "computed above 100": sum(x > 100 for x in c), "computed above 200": sum(x > 200 for x in c),
            "both within 5": sum(abs(x - y) <= 5 for x, y in both), "printed 20 or less": sum(x <= 20 for x in p),
            "printed exactly 100": sum(x == 100 for x in p)}
    for name, n in WANT.items():
        if have[name] != n:
            fault(f"{name}: {have[name]}, and the book has {n}")
    print(", ".join(f"{k} {v}" for k, v in have.items()))


def fetch(out):
    import pyarrow.parquet

    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want[NAME]:
            fault(f"{NAME} is not the file that was read for this data set")
            return
    rows = [HEAD, *yields(pyarrow.parquet.read_table(path, columns=["reaction"]).column("reaction").to_pylist())]
    if rows != extract():
        fault("the yields of the source are not those of the extract")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

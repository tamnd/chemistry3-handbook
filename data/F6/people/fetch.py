#!/usr/bin/env python3
"""The people of the volume F6, one table for each chapter.

The writers of the chapters made these tables by hand, so there is nothing to get from the network.

usage:
  python fetch.py --check     check the tables, and count the rows
"""

import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HEAD = ["name", "years", "place", "what", "source1", "source2", "remark"]


def main():
    faults, total = [], 0
    folder = os.path.join(HERE, "extract")
    for name in sorted(n for n in os.listdir(folder) if n.endswith(".csv")):
        if not re.fullmatch(r"\d\d-[a-z0-9-]+\.csv", name):
            faults.append(f"{name}: the name is not the number and the name of a chapter")
        with open(os.path.join(folder, name), newline="", encoding="utf-8") as f:
            head, *rows = list(csv.reader(f))
        if head != HEAD:
            faults.append(f"{name}: the head is not {','.join(HEAD)}")
        seen = set()
        for r in rows:
            r = dict(zip(HEAD, r))
            if not (r["name"] and r["years"] and r["place"] and r["what"]):
                faults.append(f"{name}: {r['name'] or 'a row'}: name, years, place and what must be there")
            if not r["source2"] and not r["remark"]:
                faults.append(f"{name}: {r['name']}: fewer than two sources, and the remark does not say why")
            if r["name"] in seen:
                faults.append(f"{name}: {r['name']} stands there two times")
            seen.add(r["name"])
        total += len(rows)
        print(f"{name}: {len(rows)} people")
    print(f"{total} rows")
    for text in faults:
        print("fault: " + text)
    return 1 if faults else 0


if __name__ == "__main__":
    if sys.argv[1:] != ["--check"]:
        sys.exit(__doc__)
    sys.exit(main())

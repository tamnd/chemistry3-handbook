#!/usr/bin/env python3
"""Four mean doses from the page of the scientific committee of the United Nations.

usage:
  python3 -I fetch.py --check  check the table by itself, without the network
  python3 -I fetch.py FILE     look for the numbers in the page that you have saved from
  https://www.unscear.org/unscear/en/areas-of-work/chernobyl.html
"""

import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    with open(os.path.join(HERE, "extract", "means.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    faults = [] if [r["mSv"] for r in rows] == ["120", "30", "9", "1"] else ["the table does not have its four rows"]
    if sys.argv[1:] not in ([], ["--check"]):
        with open(sys.argv[1], encoding="utf-8", errors="replace") as f:
            text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>|&nbsp;", " ", f.read()))
        faults += [f"{r['group']}: {r['mSv']} mSv not found in the page" for r in rows if not re.search(rf"\b{r['mSv']} ?mSv", text)]
        faults += [f"{r['group']}: {r['people']} people not found in the page" for r in rows if r["people"] and f"{int(r['people']):,}" not in text and f"{int(r['people']):,}".replace(",", " ") not in text]
    print("\n".join(faults) or f"{len(rows)} mean doses, no fault")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())

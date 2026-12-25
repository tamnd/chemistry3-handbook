#!/usr/bin/env python3
"""The four strong lines of mercury between 430 and 580 nm, from Table 2 of Barreto and others 2019.

usage:
  python3 -I fetch.py --check  check the extract by itself, without the network
  python3 -I fetch.py FILE     compare the extract with the page that you have saved from
  https://pmc.ncbi.nlm.nih.gov/articles/PMC6864972/
"""

import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    with open(os.path.join(HERE, "extract", "lines.csv"), newline="", encoding="utf-8") as f:
        lines = [r["line_nm"] for r in csv.DictReader(f)]
    faults = [] if lines == ["435.833", "546.074", "576.960", "579.066"] else ["the extract does not have the four lines"]
    if sys.argv[1:] not in ([], ["--check"]):
        with open(sys.argv[1], encoding="utf-8", errors="replace") as f:
            text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", f.read()))
        table = text[text.find("Hg Emission Lines"):][:900]
        faults += [f"{v} is not in the table" for v in lines if not re.search(rf"\b{re.escape(v.rstrip('0'))}\b", table)]
    print("\n".join(faults) or "four lines, no fault")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())

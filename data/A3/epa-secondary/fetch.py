#!/usr/bin/env python3
"""Three guide values for the taste and colour of tap water in the United States.

usage:
  python3 -I fetch.py --check  check the extract by itself, without the network
  python3 -I fetch.py FILE     compare the extract with the page that you have saved from
  https://www.epa.gov/sdwa/secondary-drinking-water-standards-guidance-nuisance-chemicals
"""

import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NAMES = {"Mn": "Manganese", "Fe": "Iron", "Cu": "Copper"}


def main():
    with open(os.path.join(HERE, "extract", "guide.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    faults = [] if [r["element"] for r in rows] == list(NAMES) else ["the extract does not have the three elements"]
    if sys.argv[1:] not in ([], ["--check"]):
        with open(sys.argv[1], encoding="utf-8", errors="replace") as f:
            text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", f.read()))
        for r in rows:
            if f"{NAMES[r['element']]} {r['guide_mg_per_L']} mg/L {r['effect']}" not in text:
                faults.append(f"{r['element']}: not found in the page")
    print("\n".join(faults) or f"{len(rows)} guide values, no fault")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())

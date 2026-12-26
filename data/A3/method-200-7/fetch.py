#!/usr/bin/env python3
"""Six elements of Tables 1 and 4 of Method 200.7 of the US Environmental Protection Agency.

usage:
  python3 -I fetch.py --check  check the extract by itself, without the network
  python3 -I fetch.py FILE     compare the extract with the text of the PDF (pdftotext -layout) that you have saved from
  https://www.epa.gov/sites/default/files/2015-08/documents/method_200-7_rev_5_2001.pdf
"""

import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NAMES = {"Mn": "Manganese", "Cu": "Copper", "Fe": "Iron", "Mg": "Magnesium", "Ca": "Calcium", "Na": "Sodium"}


def main():
    with open(os.path.join(HERE, "extract", "limits.csv"), newline="", encoding="utf-8") as f:
        rows = {r["element"]: r for r in csv.DictReader(f)}
    faults = [] if set(rows) == set(NAMES) else ["the extract does not have the six elements"]
    ratio = {e: 1000 * float(r["method_mg_per_L"]) / float(r["instrument_ug_per_L"]) for e, r in rows.items()}
    if max(ratio, key=ratio.get) != "Fe":
        faults.append("iron does not stand out")
    if sys.argv[1:] not in ([], ["--check"]):
        with open(sys.argv[1], encoding="utf-8", errors="replace") as f:
            text = f.read()
        for e, r in rows.items():
            one = rf"^ *{NAMES[e]} +{re.escape(r['line_nm'])} +{re.escape(r['instrument_ug_per_L'])} "
            two = rf"^ *{e} +{re.escape(r['method_mg_per_L'])}e? "
            faults += [f"{e}: not found in {t}" for t, p in (("Table 1", one), ("Table 4", two)) if not re.search(p, text, re.MULTILINE)]
    print("\n".join(faults) or f"{len(rows)} elements, no fault; iron stands out with {ratio['Fe']:.1f}")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())

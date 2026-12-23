"""Table 2 of Hudson, 1907: get the scan of the paper and check the typed numbers.

C. S. Hudson, "The catalysis by acids and bases of the mutarotation of glucose", J. Am. Chem. Soc. 29, 1571 to 1576 (1907),
doi:10.1021/ja01965a004. The scan is at Zenodo, record 1428870.

usage:
  python3 -I fetch.py DIR       download the scan to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

The check computes the column "calculated" of the paper again from its formula k = 0.0096 + 0.258 [H] + 9750 [OH], with
[H][OH] = 1.4e-14. It holds in 12 of the 13 rows. In the row of 4.4e-6 the paper has 0.0486, and the formula gives 0.0525. The
printed number belongs to 4.0e-6, so one of the two is probably a misprint.
"""

import csv
import hashlib
import http.client
import os
import sys
import time
import urllib.request

URL = "https://zenodo.org/records/1428870/files/article.pdf?download=1"
SCAN = "article.pdf"
HERE = os.path.dirname(os.path.abspath(__file__))
KW = 1.4e-14
ODD = 4.4e-6

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def check():
    with open(os.path.join(HERE, "extract", "table-2.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 13:
        fault(f"{len(rows)} rows, want 13")
    for r in rows:
        c = float(r["concentration_mol_per_L"])
        h, oh = (c, KW / c) if r["helper"] == "H" else (KW / c, c)
        k = 0.0096 + 0.258 * h + 9750 * oh
        same = abs(k - float(r["k_computed_log10_per_min"])) < 0.00016
        if same == (c == ODD):
            fault(f"{r['helper']} {c:g}: the formula gives {k:.4f}, and the table has {r['k_computed_log10_per_min']}")
    print("13 rows; the formula of the paper gives its computed column again in 12 of them")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, SCAN)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        for turn in range(5):                  # the server sometimes stops before the end
            try:
                with urllib.request.urlopen(request, timeout=60) as r:
                    data = r.read()
                break
            except http.client.IncompleteRead:
                if turn == 4:
                    raise
                time.sleep(10)
        with open(path, "wb") as f:
            f.write(data)
    with open(path, "rb") as f:
        found = hashlib.sha256(f.read()).hexdigest()
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: value for value, name in (line.split() for line in f)}
    if found != want[SCAN]:
        fault("the scan is not the one that was read")


def main(args):
    if len(args) != 1 or (args[0].startswith("-") and args[0] != "--check"):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

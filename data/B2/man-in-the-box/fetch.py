"""Check the seven rows of Table 107, and with a folder also fetch the text of the report.

    python fetch.py --check    check the rows, without the network
    python fetch.py FOLDER     the same, and get the machine-read text of the report into FOLDER

The numbers were typed from a picture of the page, so this program does not write them.
"""

import csv
import hashlib
import sys
import urllib.request
from pathlib import Path

here = Path(__file__).parent
for line in (here / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
    want, name = line.split(maxsplit=1)
    assert "/" not in name or hashlib.sha256((here / name).read_bytes()).hexdigest() == want, name

URL = "https://archive.org/download/experimentsonmet136atwa/experimentsonmet136atwa_djvu.txt"
rows = list(csv.DictReader((here / "extract/table-107.csv").open(encoding="utf-8")))
assert (here / "extract/table-107.csv").read_text() == (here / "typed-again/table-107.csv").read_text(), "the two typings differ"


def mean(kind, column):
    some = [r for r in rows if kind in ("all", r["kind"])]
    return sum(int(r["days"]) * int(r[column]) for r in some) / sum(int(r["days"]) for r in some)


# the means that the table prints itself, for days of rest, days of work and all days
for kind, income, outgo in (("rest", 2246, 2246), ("work", 4682, 4676), ("all", 3748, 3745)):
    assert abs(mean(kind, "income_kcal_per_day") - income) < 2.5, (kind, mean(kind, "income_kcal_per_day"))
    assert abs(mean(kind, "outgo_kcal_per_day") - outgo) < 1.5, (kind, mean(kind, "outgo_kcal_per_day"))
print(f"{len(rows)} rows, all checks passed")
if len(sys.argv) > 1 and sys.argv[1] != "--check":
    request = urllib.request.Request(URL, headers={"User-Agent": "textbook-check/1.0"})
    body = urllib.request.urlopen(request, timeout=120).read()
    (Path(sys.argv[1]) / "report.txt").write_bytes(body)
    print("the page is there" if b"Comparison of income and outgo" in body else "look at the text again")

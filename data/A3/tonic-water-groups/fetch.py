"""Compare the two typings of the table, and work out the numbers that the book prints from it.

    python fetch.py --check
    python fetch.py FOLDER

With a folder it also writes the article there, as the text file of Europe PMC. The article is open (CC BY 4.0). The rows come from its Table 1, and this program does not write them.
"""

import csv
import hashlib
import sys
import urllib.request
from pathlib import Path
from statistics import mean, stdev

URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11755655/fullTextXML"
SUM = "ee57e62a0b026aa34dfc3c50445bface498a67bd22238edb03494c1474ce7689"

here = Path(__file__).parent
first = (here / "extract/groups.csv").read_text()
assert first == (here / "typed-again/groups.csv").read_text(), "the two typings differ"
rows = list(csv.DictReader(first.splitlines()))
a, b = ([float(r["drink_mg_per_l"]) for r in rows if r["drink"] == d] for d in "AB")
gap = [x - y for x, y in zip(a, b, strict=True)]
assert [round(x, 2) for x in gap] == [1.28, -5.29, 1.48, 2.69, 0.36]
assert (round(mean(a), 1), round(mean(b), 1)) == (64.6, 64.5)
assert (round(mean(gap), 2), round(stdev(gap), 2), round(stdev(gap) / 5**0.5, 2)) == (0.10, 3.13, 1.40)
for r in rows:
    assert abs(25 * float(r["diluted_mg_per_l"]) - float(r["drink_mg_per_l"])) < 0.15, r
print("the two typings agree, and the numbers of the book follow from them")
if len(sys.argv) > 1 and sys.argv[1] != "--check":
    request = urllib.request.Request(URL, headers={"User-Agent": "textbook-check/1.0"})
    body = urllib.request.urlopen(request, timeout=60).read()
    print("the same file" if hashlib.sha256(body).hexdigest() == SUM else "the file has changed since 2026-12-24")
    (Path(sys.argv[1]) / "tonic-water.xml").write_bytes(body)

"""ATP and two magnesium ions of the Protein Data Bank entry 4DH3.

    python -I fetch.py --check          check the table, without the network
    python -I fetch.py FOLDER           get the entry into FOLDER and compare it with the table
    python -I fetch.py --write FOLDER   the same, and write the table
"""

import csv
import math
import sys
import urllib.request
from pathlib import Path

table = Path(__file__).parent / "extract/atoms.csv"
args = sys.argv[1:]
write = args[:1] == ["--write"]
args = args[1:] if write else args
if args and args[0] != "--check":
    entry = Path(args[0]) / "4DH3.pdb"
    if not entry.exists():
        request = urllib.request.Request("https://files.rcsb.org/download/4DH3.pdb", headers={"User-Agent": "textbook-check/1.0"})
        entry.write_bytes(urllib.request.urlopen(request, timeout=120).read())
    out = ["part,atom,element,x,y,z"]
    for line in entry.read_text(encoding="ascii").splitlines():
        if line[:6] == "HETATM" and line[17:20].strip() in ("ATP", "MG") and line[21] == "A":
            cells = (line[17:20], line[12:16], line[76:78], line[30:38], line[38:46], line[46:54])
            out.append(",".join(c.strip() for c in cells))
    text = "\n".join(out) + "\n"
    if write:
        table.write_text(text, encoding="utf-8")
    assert table.read_text(encoding="utf-8") == text, "the table is not what the entry gives"
rows = list(csv.DictReader(table.open(encoding="utf-8")))
place = {r["atom"]: [float(r[k]) for k in "xyz"] for r in rows if r["part"] == "ATP"}
metal = [[float(r[k]) for k in "xyz"] for r in rows if r["part"] == "MG"]
assert (len(place), len(metal)) == (31, 2)
for a, b in (("PG", "O3B"), ("O3B", "PB"), ("PB", "O3A"), ("O3A", "PA"), ("PA", "O5'")):
    assert 1.5 < math.dist(place[a], place[b]) < 1.75, (a, b)
for m in metal:
    near = sorted((math.dist(m, p), n) for n, p in place.items() if n[0] == "O")[:3]
    print("magnesium to", ", ".join(f"{n} {d:.2f} Å" for d, n in near))
    assert near[0][0] < 2.6
print("33 atoms, all checks passed")

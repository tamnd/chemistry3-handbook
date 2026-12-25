"""Check the seven heats of burning, and with a folder also fetch the pages that they come from.

    python fetch.py --check    check the rows, without the network
    python fetch.py FOLDER     the same, and get the seven pages of the NIST Chemistry WebBook into FOLDER

The numbers were typed from the pages, so this program does not write them.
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

rows = list(csv.DictReader((here / "extract/fatty-acids.csv").open(encoding="utf-8")))
assert (here / "extract/fatty-acids.csv").read_text() == (here / "typed-again/fatty-acids.csv").read_text(), "the two typings differ"
MASS = {"C": 12.011, "H": 1.008, "N": 14.007, "O": 15.999}


def atoms(formula):
    out, i = {}, 0
    while i < len(formula):
        j = i + 1
        while j < len(formula) and formula[j].isdigit():
            j += 1
        out[formula[i]] = out.get(formula[i], 0) + int(formula[i + 1:j] or 1)
        i = j
    return out


for r in rows:
    n = atoms(r["formula"])
    assert abs(sum(MASS[s] * k for s, k in n.items()) - float(r["molar_mass_g_per_mol"])) < 0.02, r["substance"]
    oxygen = n["C"] + n["H"] / 4 - n.get("O", 0) / 2
    per_oxygen = float(r["heat_kJ_per_mol"]) / oxygen
    assert 430 < per_oxygen < 440, (r["substance"], per_oxygen)          # the heat for a mole of oxygen is nearly the same for all seven
    assert n["C"] == int(r["carbon_atoms"]), r["substance"]
heat = [float(r["heat_kJ_per_mol"]) for r in rows]
assert all(1275 < b - a < 1305 for a, b in zip(heat, heat[1:])), "one step of two CH2 is out of line"
print(f"{len(rows)} acids, all checks passed")
if len(sys.argv) > 1 and sys.argv[1] != "--check":
    for r in rows:
        url = f"https://webbook.nist.gov/cgi/cbook.cgi?ID={r['nist_id']}&Mask=2"
        request = urllib.request.Request(url, headers={"User-Agent": "textbook-check/1.0"})
        body = urllib.request.urlopen(request, timeout=60).read()
        (Path(sys.argv[1]) / f"{r['nist_id']}.html").write_bytes(body)
        print(r["substance"], "found" if r["heat_kJ_per_mol"].rstrip("0").rstrip(".").encode() in body else "look at the page again")

"""Fetch the source of the data set rotating-disc-oxygen and check the numbers.

A. Hideg and others, raw data on Zenodo, 2026, https://zenodo.org/records/18601278, licence CC BY 4.0.

usage:
  python3 -I fetch.py DIR       read the archive from the network, make the tables in DIR and compare them with extract/
  python3 -I fetch.py --check   check the tables only, without the network

The archive has one file for each bulk pH, each metal and each speed of the disc. We make two tables of current densities. `currents.csv`
has gold and platinum at pH 10.097: the mean of the current within 5 mV around each hundredth of a volt, over the area of the disc.
`limits.csv` has gold at all seven pH: the current where the curve for 1600 turns in a minute is flattest. Date of the first download:
2026-12-24.
"""

import csv
import hashlib
import io
import math
import os
import sys
import urllib.request
import zipfile

SOURCE = "OER_fitter.zip"
URL = "https://zenodo.org/records/18601278/files/" + SOURCE + "?download=1"
HERE = os.path.dirname(os.path.abspath(__file__))
CURVES, LIMITS = "currents.csv", "limits.csv"
PHS = ("09.750", "10.097", "10.220", "10.458", "10.689", "10.904", "11.096")
SPEEDS = (400, 625, 900, 1225, 1600, 2025, 2500)                    # turns in a minute
AREA = math.pi * 0.25**2                                            # cm^2; the notebook of the authors has a disc of 0.5 cm
WINDOW = {"Au": (104, 166), "Pt": (90, 149)}                        # hundredths of a volt against the reference electrode of the file
FLAT = range(135, 156)                                              # where the flat part is looked for

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def read(raw):
    """(volts, amperes) of one file; the first line has the names of the columns."""
    return [(float(c[1]), float(c[2])) for c in (line.split("\t") for line in raw.decode("utf-8-sig").splitlines()[1:]) if len(c) >= 3]


def near(rows, v, metal="", w=0):
    """The mean current density in mA/cm^2 within 5 mV of v hundredths of a volt."""
    some = [i for e, i in rows if abs(e - v / 100) <= 0.005]
    if not some:
        raise ValueError(f"no row near {v / 100} V: {metal} {w}")
    return 1000 * sum(some) / len(some) / AREA


def text(rows):
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows(rows)
    return out.getvalue()


def tables(files):
    head = [f"j_{w}rpm" for w in SPEEDS]
    curves, limits = [["metal", "E_ref_V", *head]], [["pH", "E_ref_V", *head]]
    for metal, (low, high) in WINDOW.items():
        for v in range(low, high + 1):
            curves.append([metal, f"{v / 100:.2f}", *(f"{near(files[PHS[1], metal, w], v, metal, w):.4f}" for w in SPEEDS)])
    for ph in PHS:
        rise = {v: near(files[ph, "Au", 1600], v + 2) - near(files[ph, "Au", 1600], v - 2) for v in FLAT}
        v = min(rise, key=rise.get)
        limits.append([ph.lstrip("0"), f"{v / 100:.2f}", *(f"{near(files[ph, 'Au', w], v):.4f}" for w in SPEEDS)])
    return {CURVES: text(curves), LIMITS: text(limits)}


def table(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return [{k: v if k == "metal" else float(v) for k, v in row.items()} for row in csv.DictReader(f)]


def check():
    rows = table(LIMITS)
    for r in rows:                                                  # the current over the root of the speed, on the flat part
        ratio = [r[f"j_{w}rpm"] / math.sqrt(w) for w in SPEEDS]
        r["mean"], r["spread"] = sum(ratio) / len(ratio), (max(ratio) - min(ratio)) * len(ratio) / sum(ratio)
        if r["spread"] > 0.16:
            fault(f"pH {r['pH']}: the current on the flat part does not go with the root of the speed")
    for r in rows:                                                  # and over the concentration of the hydroxide
        r["each"] = r["mean"] / 10 ** r["pH"]
    each = [r["each"] for r in rows]
    if max(each) / min(each) > 1.2:
        fault("the current on the flat part does not go with the concentration")
    print(f"gold, seven pH and seven speeds: the limit over the root of the speed is the same within {100 * max(r['spread'] for r in rows):.0f} "
          f"percent, and over the concentration within {100 * (max(each) / min(each) - 1):.0f} percent, while both change by factors of "
          f"{math.sqrt(SPEEDS[-1] / SPEEDS[0]):.1f} and {10 ** (rows[-1]['pH'] - rows[0]['pH']):.0f}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
    with urllib.request.urlopen(request, timeout=300) as answer:
        raw = answer.read()
    if hashlib.sha256(raw).hexdigest() != want[SOURCE]:
        fault("the source is not the archive that was read for this data set")
    files = {}
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        for ph in PHS:
            for metal in WINDOW if ph == PHS[1] else ("Au",):
                for w in SPEEDS:
                    files[ph, metal, w] = read(z.read(f"src/pH{ph}/{metal}/pH{ph}_{metal}_{w:04d}rpm.tsv"))
    for name, made in tables(files).items():
        with open(os.path.join(out, name), "w", encoding="utf-8") as f:
            f.write(made)
        with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
            if f.read() != made:
                fault(f"the table {name} that comes out of the source is not the one in extract/")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

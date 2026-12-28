#!/usr/bin/env python3
"""Rows of 37 nuclides and one level from the Live Chart data service (IAEA), and the tables that Chapter 10 computes from them.

usage:
  python3 -I fetch.py --get FOLDER     download the rows into FOLDER, one request every three seconds
  python3 -I fetch.py --write FOLDER   make the files of extract/ from these rows
  python3 -I fetch.py --check          compute the tables again from nuclides.csv, without the network

The service gives one table for the ground state of a nuclide and one for its levels. Technetium-99m is a level. The
columns keep the text of the service, and nothing is rounded. The share of 0.876 is from the French tables of
radionuclides (LNHB, file of Mo-99). The five values of the logbook are invented: one wash comes six hours late.
"""

import csv
import io
import math
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
URL = "https://www-nds.iaea.org/relnsd/v1/data?fields="
GROUND = ("1n 1h 3h 4he 7li 10b 12c 13c 14c 13n 14n 16o 17o 27al 27mg 30si 30p 92mo 94mo 95mo 96mo 97mo 98mo 99mo "
          "100mo 97tc 98tc 99tc 96ru 98ru 99ru 100ru 101ru 102ru 104ru 218po 222rn")
NAMES = {"n": "nitrogen", "h": "hydrogen", "he": "helium", "li": "lithium", "b": "boron", "c": "carbon",
         "o": "oxygen", "al": "aluminium", "mg": "magnesium", "si": "silicon", "p": "phosphorus",
         "mo": "molybdenum", "tc": "technetium", "ru": "ruthenium", "po": "polonium", "rn": "radon"}
KEEP = ("z", "n", "energy", "jp", "half_life", "unc_hl", "unit_hl", "half_life_sec", "decay_1", "decay_1_%",
        "abundance", "atomic_mass", "Extraction_date")
HEAD = ("nuclide,z,n,level_keV,spin,half_life,unc,unit,half_life_s_of_service,way,percent,percent_in_nature,"
        "atomic_mass_microu,read_on")
SHARE = 0.876
U = 931.49410242          # MeV for one atomic mass unit, CODATA 2018
# the energy of nine sums of the chapter, each with whole atoms on both sides
SUMS = (("nitrogen-14 + helium-4", "oxygen-17 + hydrogen-1"), ("lithium-7 + hydrogen-1", "helium-4 + helium-4"),
        ("aluminium-27 + helium-4", "phosphorus-30 + neutron"), ("aluminium-27 + helium-4", "silicon-30 + hydrogen-1"),
        ("boron-10 + helium-4", "nitrogen-13 + neutron"), ("nitrogen-14 + neutron", "carbon-14 + hydrogen-1"),
        ("nitrogen-14 + neutron", "carbon-12 + hydrogen-3"), ("oxygen-16 + neutron", "carbon-13 + helium-4"),
        ("aluminium-27 + neutron", "magnesium-27 + hydrogen-1"))


def full(code):
    if code == "1n":
        return "neutron"
    k = next(i for i, c in enumerate(code) if c.isalpha())
    return NAMES[code[k:]] + "-" + code[:k]


def get(folder):
    os.makedirs(folder, exist_ok=True)
    jobs = [("ground_states", c, f"gs-{c}.csv") for c in GROUND.split()] + [("levels", "99tc", "lev-99tc.csv")]
    for kind, code, name in jobs:
        subprocess.run(["curl", "-sS", "--fail", "--max-time", "60", "-A", "handbook-reader/1.0", "-o",
                        os.path.join(folder, name), f"{URL}{kind}&nuclides={code}"], check=True)
        time.sleep(3)


def table(path):
    with open(path, encoding="utf-8") as f:
        lines = list(csv.reader(f))
    out = []
    for cells in lines[1:]:
        r = {}
        for name, cell in zip(lines[0], cells):
            r.setdefault(name, cell)      # the table of levels has two columns `unc_hl`, and the first one is meant
        if r.get("z"):
            out.append(r)
    return out


def write(folder):
    rows = []
    for code in GROUND.split():
        r = table(os.path.join(folder, f"gs-{code}.csv"))[0]
        rows.append([full(code)] + [(r.get(k) or "").strip() for k in KEEP])
    level = [r for r in table(os.path.join(folder, "lev-99tc.csv")) if r["energy"].strip() == "142.6836"]
    if len(level) != 1:
        raise SystemExit("the level at 142.6836 keV is not there once")
    ground = next(r for r in rows if r[0] == "technetium-99")
    got = [(level[0].get(k) or "").strip() for k in KEEP]
    got[11] = got[11] or ground[12]
    rows.insert(rows.index(ground) + 1, ["technetium-99m"] + got)
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(HEAD.split(","))
    w.writerows(rows)
    os.makedirs(OUT, exist_ok=True)
    save("nuclides.csv", buf.getvalue())
    for name, text in computed(buf.getvalue()).items():
        save(name, text)


def save(name, text):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(text)


def computed(text):
    row = {r["nuclide"]: r for r in csv.DictReader(io.StringIO(text))}
    hours = [float(row[k]["half_life"]) * {"h": 1, "d": 24, "H": 1, "D": 24}[row[k]["unit"]]
             for k in ("molybdenum-99", "technetium-99m")]
    a, b = (math.log(2) / t for t in hours)

    def mother(t):
        return 100 * math.exp(-a * t)

    def daughter(t, start=100.0):
        return start * SHARE * b / (b - a) * (math.exp(-a * t) - math.exp(-b * t))

    day = "hours,mother,daughter\n"
    for t in range(0, 25, 3):
        day += f"{t},{mother(t):.2f},{daughter(t):.2f}\n"
    week = "day,hours_since_monday_eight,mother,wash_at_eight,hours_of_the_wash_in_the_logbook,logbook\n"
    before = 0
    for name, t, real in (("Tue", 24, 24), ("Wed", 48, 54), ("Thu", 72, 72), ("Fri", 96, 96), ("Sat", 120, 120)):
        week += (f"{name},{t},{mother(t):.2f},{daughter(24, mother(t - 24)):.2f},{real},"
                 f"{daughter(real - before, mother(before)):.2f}\n")
        before = real
    mass = {k: float(r["atomic_mass_microu"]) / 1e6 for k, r in row.items()}
    energy = "before,after,Q_MeV\n"
    for left, right in SUMS:
        q = (sum(mass[k] for k in left.split(" + ")) - sum(mass[k] for k in right.split(" + "))) * U
        energy += f"{left},{right},{q:.4f}\n"
    return {"day.csv": day, "week.csv": week, "energies.csv": energy}


def check():
    with open(os.path.join(OUT, "nuclides.csv"), encoding="utf-8") as f:
        text = f.read()
    bad = []
    for name, new in computed(text).items():
        with open(os.path.join(OUT, name), encoding="utf-8") as f:
            if f.read() != new:
                bad.append(f"{name} is not what the program makes")
    for left, right in SUMS:              # both sums of each reaction
        for column in ("z", "n"):
            row = {r["nuclide"]: int(r[column]) for r in csv.DictReader(io.StringIO(text))}
            if sum(row[k] for k in left.split(" + ")) != sum(row[k] for k in right.split(" + ")):
                bad.append(f"{left} and {right}: the sums of {column} differ")
    for b in bad:
        print("fault:", b)
    print("not good" if bad else "good")
    return 1 if bad else 0


def main(args):
    if len(args) == 2 and args[0] == "--get":
        get(args[1])
        return 0
    if len(args) == 2 and args[0] == "--write":
        write(args[1])
        return 0
    if args == ["--check"]:
        return check()
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

#!/usr/bin/env python3
"""Half-lives, ways of decay, shares and masses of 28 nuclides from the Live Chart data service (IAEA).

usage:
  python3 -I fetch.py --get FOLDER     download the rows into FOLDER, one request every three seconds
  python3 -I fetch.py --write FOLDER   make the files of extract/ from these rows
  python3 -I fetch.py --check          compute the second file again from the first one, without the network

The service gives one table for the ground state of a nuclide and one for its levels. Technetium-99m and the
excited protactinium-234 are levels. The columns keep the text of the service, and nothing is rounded.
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
GROUND = ("7be 14c 18f 40k 60co 90sr 99mo 99tc 131i 137cs 177lu 206pb 210pb 210bi 210po 214pb 214bi 214po 218po "
          "222rn 226ra 230th 232th 234th 234u 238u 289fl").split()
LEVELS = {"99tc": ("technetium-99m", "142.6836"), "234pa": ("protactinium-234m", "76.5")}
NAMES = {"be": "beryllium", "c": "carbon", "f": "fluorine", "k": "potassium", "co": "cobalt", "sr": "strontium",
         "mo": "molybdenum", "tc": "technetium", "i": "iodine", "cs": "caesium", "lu": "lutetium", "pb": "lead",
         "bi": "bismuth", "po": "polonium", "rn": "radon", "ra": "radium", "th": "thorium", "u": "uranium",
         "fl": "flerovium", "pa": "protactinium"}
KEEP = ("z", "n", "energy", "half_life", "unc_hl", "unit_hl", "half_life_sec", "decay_1", "decay_1_%", "unc_1",
        "decay_2", "decay_2_%", "unc_2", "abundance", "atomic_mass", "Extraction_date")
HEAD = ("nuclide,z,n,level_keV,half_life,unc,unit,half_life_s_of_service,way_1,percent_1,unc_1,way_2,percent_2,"
        "unc_2,percent_in_nature,atomic_mass_microu,read_on")
NA = 6.02214076e23
UNIT = {"Y": 365.25 * 86400, "d": 86400.0, "D": 86400.0, "h": 3600.0, "H": 3600.0, "m": 60.0, "M": 60.0, "s": 1.0,
        "S": 1.0, "ms": 1e-3, "us": 1e-6, "µs": 1e-6}


def full(code):
    k = next(i for i, c in enumerate(code) if c.isalpha())
    return NAMES[code[k:]] + "-" + code[:k]


def get(folder):
    os.makedirs(folder, exist_ok=True)
    jobs = [("ground_states", c, "gs") for c in GROUND + ["234pa"]] + [("levels", c, "lv") for c in LEVELS]
    for table, code, short in jobs:
        path = os.path.join(folder, f"{short}-{code}.csv")
        subprocess.run(["curl", "-sS", "--fail", "--max-time", "60", "-A", "handbook-reader/1.0", "-o", path,
                        f"{URL}{table}&nuclides={code}"], check=True)
        time.sleep(3)


def table(path):
    with open(path, encoding="utf-8") as f:
        lines = list(csv.reader(io.StringIO(f.read())))
    out = []
    for cells in lines[1:]:
        r = {}
        for name, cell in zip(lines[0], cells):
            r.setdefault(name, cell)      # the table of levels has two columns `unc_hl`, and the first one is meant
        if r.get("z"):
            out.append(r)
    return out


def row(name, r, mass=""):
    got = [(r.get(k) or "").strip() for k in KEEP]
    got[14] = got[14] or mass
    return [name] + got


def write(folder):
    rows = []
    for code in GROUND:
        rows.append(row(full(code), table(os.path.join(folder, f"gs-{code}.csv"))[0]))
    for code, (name, energy) in LEVELS.items():
        ground = table(os.path.join(folder, f"gs-{code}.csv"))[0]
        level = [r for r in table(os.path.join(folder, f"lv-{code}.csv")) if r["energy"].strip() == energy]
        if len(level) != 1:
            raise SystemExit(f"{name}: the level at {energy} keV is not there once")
        rows.append(row(name, level[0], ground["atomic_mass"].strip()))
    rows.sort(key=lambda r: (int(r[1]) + int(r[2]), int(r[1]), float(r[3] or 0)))
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(HEAD.split(","))
    w.writerows(rows)
    os.makedirs(OUT, exist_ok=True)
    save("nuclides.csv", buf.getvalue())
    save("computed.csv", computed(buf.getvalue()))


def save(name, text):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(text)


def computed(text):
    """Decay constant, mean life, activity of one gram and atoms behind 1 Bq, with a year of 365.25 days."""
    out = "nuclide,half_life_s,decay_constant_per_s,mean_life_s,becquerels_in_1_g,atoms_behind_1_Bq\n"
    for r in csv.DictReader(io.StringIO(text)):
        if r["half_life"] == "STABLE":
            continue
        t = float(r["half_life"]) * UNIT[r["unit"]]
        rate = math.log(2) / t
        molar = float(r["atomic_mass_microu"]) / 1e6 + float(r["level_keV"] or 0) / 931494.1
        out += f"{r['nuclide']},{t:.5g},{rate:.5g},{1 / rate:.5g},{rate * NA / molar:.4g},{1 / rate:.4g}\n"
    return out


def check():
    with open(os.path.join(OUT, "nuclides.csv"), encoding="utf-8") as f:
        text = f.read()
    with open(os.path.join(OUT, "computed.csv"), encoding="utf-8") as f:
        old = f.read()
    bad = [] if computed(text) == old else ["computed.csv is not what the program makes"]
    for r in csv.DictReader(io.StringIO(text)):
        if r["half_life"] == "STABLE":
            continue
        t, s = float(r["half_life"]) * UNIT[r["unit"]], float(r["half_life_s_of_service"])
        if abs(t / s - 1) > 1e-4:
            bad.append(f"{r['nuclide']}: {t} s from the half-life and {s} s in the service")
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

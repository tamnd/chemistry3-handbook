"""Fetch the source of the data set rossini-1931 and check the numbers.

F. D. Rossini, "The heat of formation of water", Bureau of Standards Journal of Research 6, 1-35 (1931),
doi:10.6028/jres.006.001, and his correction, volume 7, 329-330 (1931), doi:10.6028/jres.007.017.

usage:
  python3 -I fetch.py DIR       download the two scans to DIR and check them, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

The numbers are typed from the page images, so the program cannot read them from the scan. The scan is there for a person
who wants to compare. Date of the first download: 2026-12-22.

The checks:
  * each row of the two calibration tables: current times voltage times time is the energy, the energy divided by the rise
    is the heat capacity, and the two corrections give the heat capacity of the last column;
  * each row of the two combustion tables, from the rise to the heat of one mole at 25 C;
  * the means and the average deviations are those that the paper and the correction print.
Places of the paper that do not fit are in KNOWN. The extract keeps the printed numbers.
"""

import csv
import hashlib
import os
import sys
import urllib.request

SITE = "https://nvlpubs.nist.gov/nistpubs/jres/"
SCANS = {"jres.006.001.pdf": "6/jresv6n1p1_A2b.pdf", "jres.007.017.pdf": "7/jresv7n2p329_A2b.pdf"}
HERE = os.path.dirname(os.path.abspath(__file__))
MOLAR = 18.0156                                    # g/mol of water in 1931
WATER = 4.175                                      # J/(g K), the heat capacity of water in the paper
KNOWN = {
    ("1", "C_ref"): "the correction for the water is -39.20 in print; 21.35 g and the last column need -89.20",
    ("1", "to_water"): "the same misprint",
    ("5", "energy"): "current times voltage times time is 2.3 J less than the energy in print",
    ("9", "energy"): "the energy is 42,717.4 in print; the rise and the heat capacity need 43,717.4, and a time of 660.86 s",
    ("9", "C"): "the same misprint of the energy",
    ("13", "C_ref"): "the correction for the water is -0.34 in print; 0.20 g and the last column need -0.84",
    ("13", "to_water"): "the same misprint",
    ("G", "reaction"): "the total and the corrections give 44,312.5, print has 44,313.1",
    ("S-CC", "total"): "C is 15,617.9 in print; the rise and the total need 15,717.9",
    ("S-D", "Q25"): "the parts give 285,836, print has 285,833",
    ("S-E", "Q25"): "the parts give 285,769, print has 285,768",
    ("S-BB", "Q25"): "the parts give 285,767, print has 285,769",
}

faults, met = [], set()


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8") as f:
        return [{k: v if k in ("set", "run") else float(v) for k, v in row.items()} for row in csv.DictReader(f)]


def near(run, what, got, want, tol):
    if abs(got - want) <= tol:
        return
    if (run, what) in KNOWN:
        met.add((run, what))
    else:
        fault(f"run {run}, {what}: {got:.6g}, want {want:.6g} within {tol:g}")


def rows():
    for r in table("calibration"):
        n = r["run"]
        near(n, "energy", r["current_A"] * r["voltage_V"] * r["time_s"], r["energy_J"], 0.1)
        near(n, "C", r["energy_J"] / r["dt_K"], r["C_J_per_K"], 0.06)
        near(n, "C_ref", r["C_J_per_K"] + r["to_T"] + r["to_water"], r["C_ref"], 0.1)
        near(n, "to_water", (3700 - r["water_g"]) * WATER, r["to_water"], 0.15)
    for r in table("combustion"):
        n = r["run"]
        near(n, "total", r["dt_K"] * r["C_J_per_K"], r["total_J"], 0.1)
        near(n, "reaction", r["total_J"] - r["gas_J"] - r["vapour_J"] - r["spark_J"], r["reaction_J"], 0.05)
        near(n, "Q", r["reaction_J"] / r["n_mol"], r["Q"], 1.5)
        near(n, "Q25", r["Q"] + r["to_25C"] + r["to_1atm"], r["Q25"], 0.5)
        near(n, "half of the water", r["n_mol"] * MOLAR / 2, r["half_g"], 0.05)
        near(n, "to_25C", 32 * (r["T_C"] - 25), r["to_25C"], 0.6)
        near(n, "to_1atm", 5 * (r["p_mmHg"] - 760), r["to_1atm"], 0.5)
    for key in KNOWN:
        if key not in met:
            fault(f"{key} is in KNOWN and fits now")


def spread(xs):
    m = sum(xs) / len(xs)
    s = (sum((x - m) ** 2 for x in xs) / (len(xs) - 1)) ** 0.5
    return m, s, sum(abs(x - m) for x in xs) / len(xs)


def means():
    runs = table("combustion")
    # set, with the pressure correction or not, the mean and the average deviation in print
    for name, wrong, mean, dev in (("1", True, 285749, 53), ("2", True, 285781, 28), ("1", False, 285756, 43),
                                   ("2", False, 285788, 23)):
        xs = [r["Q25"] if wrong else r["Q"] + r["to_25C"] for r in runs if r["set"] == name]
        m, s, d = spread(xs)
        near("all", f"mean of set {name}", m, mean, 1)
        near("all", f"average deviation of set {name}", d, dev, 1)
        print(f"set {name}, {'with' if wrong else 'without'} the pressure correction: {m:.0f} J/mol, "
              f"standard deviation {s:.0f}, standard error {s / len(xs) ** 0.5:.0f}")
    print(f"{len(KNOWN)} places of the paper are known not to fit; see KNOWN")


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, address in SCANS.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(SITE + address, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
        if sha256(path) != want[name]:
            fault(f"{name} is not the file that was read for this data set; compare the tables by eye")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    rows()
    means()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

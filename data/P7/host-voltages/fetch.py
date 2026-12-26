"""Fetch three files of the data set host-voltages, thin them out and check the numbers.

E. Flores, N. Krishnamurthi, M. Stokes-Rodriguez, T. Guldahl, M. Hakim and S. Clark, Half-Cell Open-Circuit Voltage of Several Lithium-Ion
Battery Active Materials Measured under Various Electrochemical Protocols, Zenodo (2026), version 2, doi:10.5281/zenodo.19677094, licence CC BY 4.0.

usage:
  python3 -I fetch.py DIR       download the files to DIR (9 MB), compare the checksums, write extract/ again, then check (needs numpy and pyarrow)
  python3 -I fetch.py --check   check the numbers only, without the network and without other packages

Date of the first download: 2026-12-24.

The checks:
  * three hosts, filled and emptied once each, with 201 readings for each way, and shares from 0 to 1 that only grow;
  * the voltage of a host against lithium metal falls while it is filled and climbs while it is emptied;
  * iron phosphate stays within 15 mV between 5 and 90 percent, the oxide falls by 0.33 V between 20 and 80 percent;
  * the return of charge of graphite is 94.6 percent in the first cycle and 99.3 to 99.4 percent in the next four.
"""

import csv
import hashlib
import os
import sys
import urllib.request

URL = "https://zenodo.org/records/19677094/files/{}?download=1"
HERE = os.path.dirname(os.path.abspath(__file__))
FILES = {
    "graphite": "sintef__sintef-graphite-R2032-intelligent-1d5628__20250528__p-ocv__RT.bdf.parquet",
    "LFP": "sintef__sintef-lfp-R2032-gelon-178617__20250706__p-ocv__RT.bdf.parquet",
    "NMC111": "sintef__sintef-nmc111-R2032-customcells-6115bb__20250720__p-ocv__RT.bdf.parquet",
}
CYCLE, POINTS = 3, 201
CURVES = ["host", "way", "share", "charge_mAh", "voltage_V"]
RETURN = ["host", "cycle", "charge_in_mAh", "charge_out_mAh"]

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.reader(f))


def write(name, rows):
    with open(os.path.join(HERE, "extract", name), "w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows(rows)


def at(curve, x):
    for (a, u), (b, v) in zip(curve, curve[1:]):
        if a <= x <= b:
            return u + (v - u) * (x - a) / (b - a)
    raise ValueError(x)


def check():
    rows, back = table("curves.csv"), table("return-of-charge.csv")
    if rows[0] != CURVES or back[0] != RETURN:
        fault("a header is not the one of this program")
    curves = {}
    for host, way, share, _charge, voltage in rows[1:]:
        curves.setdefault((host, way), []).append((float(share), float(voltage)))
    if len(curves) != 6:
        fault("there are not six curves")
    for (host, way), c in curves.items():
        if len(c) != POINTS or c[0][0] != 0 or c[-1][0] != 1 or any(a[0] >= b[0] for a, b in zip(c, c[1:])):
            fault(f"{host} {way}: the shares are not right")
        if (c[0][1] > c[-1][1]) != (way == "in"):
            fault(f"{host} {way}: the voltage runs the wrong way")
    iron, oxide, coal = curves["LFP", "in"], curves["NMC111", "in"], curves["graphite", "in"]
    flat = at(iron, 0.05) - at(iron, 0.90)
    fall = at(oxide, 0.20) - at(oxide, 0.80)
    if not 0 < flat < 0.015:
        fault(f"iron phosphate moves by {flat:.4f} V")
    if not 0.325 < fall < 0.340:
        fault(f"the oxide falls by {fall:.3f} V")
    if not (3.80 < at(oxide, 0.5) < 3.81 and 0.095 < at(coal, 0.5) < 0.105):
        fault("a voltage at one half is not the one of the first download")
    r = [float(o) / float(i) for h, _c, i, o in back[1:] if h == "graphite"]
    if len(r) != 5 or not 0.945 < r[0] < 0.947 or not all(0.992 < x < 0.995 for x in r[1:]):
        fault(f"the return of charge of graphite is {r}")
    print(f"iron phosphate {1000 * flat:.1f} mV, oxide {1000 * fall:.0f} mV, graphite returns {', '.join(f'{100 * x:.1f}' for x in r)} percent")


def fetch(out):
    import numpy as np
    import pyarrow.parquet as pq

    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    curves, back = [CURVES], [RETURN]
    for host, name in FILES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(URL.format(name), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want.get(name):
                fault(f"{name} is not the file of the first download")
        t = pq.read_table(path)
        cycle, current, voltage, charge = (t[k].to_numpy() for k in ("Cycle Count / 1", "Current / A", "Voltage / V", "Cumulative Capacity / Ah"))

        def run(n, sign):
            m = (cycle == n) & (np.sign(current) == sign)
            q = 1000 * charge[m]
            return q - q[0], voltage[m]

        # The cell has lithium metal on the other side: when it gives current (negative sign in the file), lithium goes into the host.
        for way, sign in (("in", -1), ("out", 1)):
            q, v = run(CYCLE, sign)
            # The reading that is nearest to each step of half a percent; nothing is averaged.
            pick = [int(np.argmin(np.abs(q - q[-1] * k / (POINTS - 1)))) for k in range(POINTS)]
            pick[0], pick[-1] = 0, len(q) - 1
            curves += [[host, way, f"{q[i] / q[-1]:.5f}".rstrip("0").rstrip("."), f"{q[i]:.5f}", f"{v[i]:.5f}"] for i in pick]
        back += [[host, n, f"{run(n, -1)[0][-1]:.5f}", f"{run(n, 1)[0][-1]:.5f}"] for n in range(1, 6)]
    write("curves.csv", curves)
    write("return-of-charge.csv", back)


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

"""Fetch the source of the data set capacitor-spectrum, take the three columns and check the numbers.

M. A. Danzer, C. Plank and T. Rüther, Impedance data for various electrochemical and electrical systems, Zenodo (2024),
doi:10.5281/zenodo.10794584, licence CC BY 4.0. The file dlc.json is the double-layer capacitor.

usage:
  python3 -I fetch.py DIR       download dlc.json to DIR, compare its checksum, write extract/ again, then check
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the first download: 2026-12-24.

The checks:
  * 29 frequencies from 978.53 Hz down to 0.1 Hz;
  * the curve crosses the level axis once, near 37 Hz, at 0.142 thousandths of an ohm;
  * the farads of the points are about 720 at 19 Hz and 2700 at 0.1 Hz, and from 10 Hz down they grow with each slower wave;
  * the piece from 19.3 to 3.73 Hz climbs at 53 degrees, and the last piece at 90 degrees.
"""

import csv
import hashlib
import json
import math
import os
import sys
import urllib.request

SOURCE = "dlc.json"
URL = "https://zenodo.org/records/10794584/files/dlc.json?download=1"
HERE = os.path.dirname(os.path.abspath(__file__))
HEAD = ["frequency_Hz", "z_real_ohm", "z_imag_ohm"]

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def check():
    with open(os.path.join(HERE, "extract", "capacitor.csv"), encoding="utf-8") as f:
        rows = list(csv.reader(f))
    if rows[0] != HEAD:
        fault("the header is not the one of this program")
    z = [tuple(map(float, r)) for r in rows[1:]]
    if len(z) != 29 or z[0][0] != 978.53 or z[-1][0] != 0.1 or z != sorted(z, reverse=True):
        fault("the frequencies are not the 29 of the file")
    cut = [(p, q) for p, q in zip(z, z[1:]) if p[2] > 0 >= q[2]]
    if len(cut) != 1 or not (37 < cut[0][0][0] < 60 or 37 < cut[0][1][0] < 38):
        fault(f"the curve crosses the axis at {cut}")
    at = {round(p[0], 3): p for p in z}
    farads = [1 / (2 * math.pi * f * -b) for f, a, b in z if f < 20]
    if farads[2:] != sorted(farads[2:]) or not (700 < farads[0] < 750 and 2650 < farads[-1] < 2750):
        fault(f"the farads go from {farads[0]:.0f} to {farads[-1]:.0f}")

    def angle(slow, fast):
        return math.degrees(math.atan2(at[fast][2] - at[slow][2], at[slow][1] - at[fast][1]))

    first, last = angle(3.728, 19.307), angle(0.1, 0.193)
    if abs(first - 53) > 1 or abs(last - 90) > 1.5:
        fault(f"the pieces climb at {first:.1f} and {last:.1f} degrees")
    print(f"capacitor: {farads[0]:.0f} F at 19.3 Hz, {farads[-1]:.0f} F at 0.1 Hz, slopes {first:.1f} and {last:.1f} degrees")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, SOURCE)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        data = f.read()
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    if hashlib.sha256(data).hexdigest() != want.get(SOURCE):
        fault("dlc.json is not the file of the first download")
    d = json.loads(data)
    with open(os.path.join(HERE, "extract", "capacitor.csv"), "w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows([HEAD] + [list(r) for r in zip(d["f"], d["z_real"], d["z_imag"])])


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

#!/usr/bin/env python3
"""The viscosity of liquid water at 0.1 MPa from equation 7 of IAPWS SR6-08(2011). The table is computed, and nothing is fetched.

usage:
  python fetch.py --check     compute the table again and compare it with extract/water.csv
  python fetch.py --write     write extract/water.csv
"""

import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(HERE, "extract", "water.csv")
TERMS = ((280.68, -1.9), (511.45, -7.7), (61.131, -19.6), (0.45903, -40.0))


def viscosity(kelvin):
    """Equation 7 of the release, in mPa s. It holds from 253.15 to 383.15 K."""
    x = kelvin / 300
    return 1e-3 * sum(a * x ** b for a, b in TERMS)


def text():
    lines = ["t_C,T_K,viscosity_mPa_s,ln_viscosity"]
    for t in range(0, 101, 5):
        eta = viscosity(t + 273.15)
        lines.append(f"{t},{t + 273.15:.2f},{eta:.4f},{math.log(eta):.4f}")
    return "\n".join(lines) + "\n"


def main(args):
    if args == ["--write"]:
        os.makedirs(os.path.dirname(FILE), exist_ok=True)
        with open(FILE, "w", encoding="utf-8", newline="") as f:
            f.write(text())
        return 0
    if args != ["--check"]:
        print(__doc__)
        return 2
    faults = 0
    if round(1000 * viscosity(298.15), 2) != 890.00:
        print("fault: the viscosity at 298.15 K is not 890.00 µPa s, the check value in Table 8 of the release")
        faults = 1
    with open(FILE, encoding="utf-8", newline="") as f:
        if f.read() != text():
            print("fault: extract/water.csv is not what the equation gives")
            faults = 1
    if not faults:
        print("21 rows are what the equation gives, and the check value of the release is met")
    return faults


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

#!/usr/bin/env python3
"""Make the invented samples of E4 Chapter 7 and check them.

Nobody measured them. We chose an age, a start and a small error for each point, so this program is the source. The half-life of
rubidium-87 is real (../uranium-and-rubidium). The random digits come from a fixed seed. No network is used.

usage:
  python3 -I fetch.py --write   write the files of extract/
  python3 -I fetch.py --check   compare the files with the program
"""

import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HALF = 49.7                                       # half-life of rubidium-87 in thousand million years


def slope(age):
    """The slope of an isochron for an age in thousand million years."""
    return math.exp(math.log(2) / HALF * age) - 1


def granite():
    """Five minerals of the data lab: 1.40 thousand million years, start 0.7060, errors that we chose."""
    rows = (("plagioclase", 0.2, 0.0010), ("hornblende", 1.1, -0.0018), ("K-feldspar", 3.0, 0.0026), ("muscovite", 5.8, -0.0030), ("biotite", 9.4, 0.0012))
    return ["mineral,rb87_sr86,sr87_sr86"] + [f"{n},{x},{0.7060 + slope(1.40) * x + e:.4f}" for n, x, e in rows]


def gneiss():
    """Five minerals of a problem: 2.70 thousand million years, start 0.7020; the biotite was opened again 1.80 thousand million years ago."""
    rows = (("apatite", 0.02, 0.0001), ("plagioclase", 0.15, -0.0002), ("K-feldspar", 1.60, 0.0004), ("muscovite", 4.00, -0.0003))
    out = [f"{n},{x},{0.7020 + slope(2.70) * x + e:.4f}" for n, x, e in rows]
    back = 0.7020 + 0.15 * slope(2.70) - 0.15 * slope(1.80)     # the biotite shared its strontium with the plagioclase
    return ["mineral,rb87_sr86,sr87_sr86"] + out + [f"biotite,8.00,{back + 8.00 * slope(1.80):.4f}"]


def mixing():
    """Five mixtures of two melts for a problem: melt A with 600 ppm Sr, 0.2 and 0.7040; melt B with 100 ppm Sr, 4.0 and 0.7400."""
    out = ["percent_of_melt_A,strontium_ppm,rb87_sr86,sr87_sr86"]
    for a in (100, 80, 60, 40, 20, 0):
        sr = 6.0 * a + 1.0 * (100 - a)
        k = 6.0 * a / sr
        out.append(f"{a},{sr:.0f},{0.2 * k + 4.0 * (1 - k):.3f},{0.7040 * k + 0.7400 * (1 - k):.4f}")
    return out


def digits():
    """Twenty rows of twenty digits for the paper lab: a hundred each of 1, 2, 3 and 4, shuffled with a fixed seed."""
    bag = list("1234" * 100)
    random.Random(1964).shuffle(bag)
    return ["row,digits"] + [f"{r + 1}," + "".join(bag[20 * r:20 * r + 20]) for r in range(20)]


FILES = {"granite.csv": granite, "gneiss.csv": gneiss, "mixing.csv": mixing, "digits.csv": digits}


def main():
    for name, make in FILES.items():
        path, text = os.path.join(HERE, "extract", name), "\n".join(make()) + "\n"
        if sys.argv[1:] == ["--write"]:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
        elif sys.argv[1:] == ["--check"]:
            with open(path, encoding="utf-8") as f:
                if f.read() != text:
                    sys.exit(f"extract/{name} is not what the program makes")
        else:
            sys.exit(__doc__)
    print("good: four files")


if __name__ == "__main__":
    main()

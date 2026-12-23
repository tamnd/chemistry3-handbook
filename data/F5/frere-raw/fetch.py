"""Check the three raw files of the data set frere-raw against the archive they come from.

J.-M. Frère, O. Verlaine and A. Matagne, Scientific Reports 13, 15053 (2023), doi:10.1038/s41598-023-41805-y. Data:
doi:10.5281/zenodo.10059024, licence CC BY 4.0.

usage:
  python3 -I fetch.py DIR       compare raw/ with the files in DIR, byte for byte, then check
  python3 -I fetch.py --check   check the numbers only, without the network

DIR is filled by data/P4/frere-enzyme/fetch.py DIR, which asks the archive for the 18 files. This program needs no network.

The checks: the number of lines, of readings and of times with two points in each file, and a step of 0.5 s between any two
readings after the second point is taken out.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WANT = {"vo201": (145, 133, 13), "vo401": (172, 160, 40), "vo604": (155, 143, 23)}      # lines, readings, times with two points


def read(name):
    with open(os.path.join(HERE, "raw", name + ".csv"), encoding="latin-1", newline="") as f:
        return f.read()


def check():
    faults = 0
    for name, want in WANT.items():
        lines = read(name).split("\r\n")
        if lines and lines[-1] == "":
            lines.pop()
        first = next(i for i, line in enumerate(lines) if line.startswith("min;")) + 1
        times = []
        for line in lines[first:]:
            if line.strip("; ") == "":
                break
            times.append(line.split(";")[0])
        damaged = [t for t in times if t.count(".") == 2]
        minutes = [float(t.split(".")[0] + "." + "".join(t.split(".")[1:])) for t in times]
        steps = [60 * (b - a) for a, b in zip(minutes, minutes[1:])]
        got = (len(lines), len(times), len(damaged))
        ok = got == want and max(abs(s - 0.5) for s in steps) < 1e-4
        faults += not ok
        print(f"{name}: {got[0]} lines, {got[1]} readings, {got[2]} times with two points, steps from {min(steps):.5f} to {max(steps):.5f} s:",
              "good" if ok else f"fault, wanted {want}")
    return faults


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    faults = 0
    if args[0] != "--check":
        for name in WANT:
            with open(os.path.join(args[0], name + ".csv"), "rb") as a, open(os.path.join(HERE, "raw", name + ".csv"), "rb") as b:
                same = a.read() == b.read()
            faults += not same
            print(f"{name}: raw/ and the archive are", "the same" if same else "NOT the same")
    return 1 if faults + check() else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

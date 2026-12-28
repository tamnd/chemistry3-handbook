"""Make the pattern of the paper lab and the six blocks of the data lab of M3 Chapter 2, and check them.

Nothing is fetched here: all numbers are invented. A program puts 60 starts in a square with an edge of 20 steps, and the grain of a
start is all that lies nearer to it than to any other start. The grains are taken in a shuffled order, and each becomes dark as long
as the dark share stays below 0.315. So the true share is known.

usage:
  python3 -I fetch.py --check   make all again and compare it with the files of extract/
  python3 -I fetch.py --write   the same, and write the files of extract/

Date of the first run: 2026-12-28.
"""

import csv
import io
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "figs" / "M3"))
from _micro import area, at, cells, starts  # noqa: E402

SIDE, GRAINS, SEED, LIMIT = 20.0, 60, 3, 0.315
NETS = {"first": (1.0, 1.0), "second": (0.3, 1.6), "third": (1.7, 0.5)}      # the lower left point of the net of 10 x 10 points, 2 steps apart
FULL = 3.987                                                                 # g/cm3, alumina without pores (wikipediaaluminiumoxide2026)
BLOCKS = {"A": (7.90, 20, 20, 5, 0.00), "B": (8.64, 30, 20, 4, 0.20), "C": (12.00, 25, 25, 8, 1.95),
          "D": (15.15, 40, 10, 10, 0.02), "E": (22.60, 50, 50, 2, 0.01), "F": (6.73, 15, 15, 15, 0.10)}      # g, mm, mm, mm, g of water


def pattern():
    """The starts, the numbers of the dark grains, and the dark share of the area."""
    seeds = starts(GRAINS, SIDE, SIDE, SEED)
    parts = [area(p) / SIDE**2 for p in cells(seeds, SIDE, SIDE)]
    order, dark, share = list(range(GRAINS)), set(), 0.0
    random.Random(1000 + SEED).shuffle(order)
    for i in order:
        if share + parts[i] < LIMIT:
            dark.add(i)
            share += parts[i]
    return seeds, dark, share


def hits(seeds, dark, ox, oy):
    """How many of the 100 points of a net lie on dark grains."""
    return sum(at(seeds, ox + 2 * i, oy + 2 * j) in dark for i in range(10) for j in range(10))


def table(rows):
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows(rows)
    return out.getvalue()


def make():
    seeds, dark, share = pattern()
    files = {"starts.csv": table([("x", "y", "dark"), *((f"{x:.4f}", f"{y:.4f}", int(i in dark)) for i, (x, y) in enumerate(seeds))])}
    files["nets.csv"] = table([("net", "x_of_first_point", "y_of_first_point", "hits"), *((k, *v, hits(seeds, dark, *v)) for k, v in NETS.items())])
    rows = []
    for k, (m, x, y, z, w) in BLOCKS.items():
        rho = 1000 * m / (x * y * z)
        rows.append((k, f"{m:.2f}", x, y, z, f"{w:.2f}", f"{rho:.2f}", f"{1 - rho / FULL:.3f}"))
    files["blocks.csv"] = table([("block", "mass_g", "a_mm", "b_mm", "c_mm", "water_g", "density_g_cm3", "porosity"), *rows])
    q = random.Random(5)
    many = [hits(seeds, dark, q.uniform(0, 2), q.uniform(0, 2)) for _ in range(400)]
    mean = sum(many) / 400
    return files, share, len(dark), (min(many), max(many), (sum((v - mean) ** 2 for v in many) / 400) ** 0.5)


def main():
    files, share, dark, (low, high, spread) = make()
    faults = []
    if (round(share, 4), dark, low, high, round(spread, 1)) != (0.3103, 18, 26, 36, 2.3):
        faults.append("the share, the number of dark grains or the 400 counts have changed")
    for name, text in files.items():
        path = HERE / "extract" / name
        if "--write" in sys.argv:
            path.write_text(text)
        elif not path.exists() or path.read_text() != text:
            faults.append(f"{name} is not what the program makes")
    print(f"dark share {share:.4f} in {dark} of {GRAINS} grains; 400 nets: {low} to {high} hits, spread {spread:.1f}")
    print("\n".join(faults) or "all numbers agree")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())

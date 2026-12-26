"""P6, Chapter 9, fig:lef-check-fault. Nine molecules with two faults: a line with two atoms, a molecule with three."""

from _p6_09 import FULL, near_atoms, page, random_sheet, water_sheet
from chb.figlib import figure

COLOURS = "real"
FAR = {"R": (0, 1, "L"), "L": (0, -1, "R"), "U": (-1, 0, "D"), "D": (1, 0, "U")}


def faults(atoms):
    """The molecules without two near atoms, and the lines without one atom, for a sheet of nine molecules with cut edges."""
    wrong = {(i, j): n for i in range(3) for j in range(3) if (n := sum((i, j, m) in atoms for m in FAR)) != 2}
    lines = {}
    for i in range(3):
        for j in range(3):
            for m, (di, dj, back) in FAR.items():
                key = frozenset({(i, j), (i + di, j + dj)})
                lines[key] = ((i, j, m) in atoms) + ((i + di, j + dj, back) in atoms)
    return wrong, {tuple(sorted(k)): n for k, n in lines.items() if n != 1}


def with_faults():
    """Take a good sheet. Put a second atom on the first line of the upper row, move atoms along a path so that no molecule has three
    because of it, and let one more atom come to the middle of the lower row from outside."""
    for seed in range(4000):
        s = near_atoms(*random_sheet(3, 3, seed))
        if (0, 0, "R") not in s or (0, 1, "U") not in s or (3, 1, "U") not in s:
            continue
        s = (s - {(0, 1, "U"), (3, 1, "U")}) | {(-1, 1, "D"), (0, 1, "L"), (2, 1, "D")}
        if faults(s) == ({(2, 1): 3}, {((0, 0), (0, 1)): 2}):
            return s
    raise AssertionError("no such sheet")


@figure("p6-09-check-find-the-fault", size=(0.8 * FULL, 2.7), kind="drawing",
        alt="Nine water molecules on a flat square sheet, three rows of three. Each line between two oxygen atoms has a hydrogen atom near "
            "one of its ends, with two faults for the reader to find.")
def f(c):
    page(c, 0.8 * FULL, 2.7)
    a = 2.1
    water_sheet(c, 0.4 * 2.54 * FULL - a, 0.5 * 2.54 * 2.7 + 0.86 * a, with_faults(), 3, 3, 0.86 * a, big=0.25, small=0.14, reach=0.72)

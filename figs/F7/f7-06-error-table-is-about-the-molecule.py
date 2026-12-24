"""F7, Chapter 6, fig:chr-error-own. Ammonia, trichloromethane and a stool with three legs, and one table for all."""

import math

import numpy as np
from _f7 import page
from _f7_02 import read, upright
from _f7_06 import DARK, HEAD, PAPER, ROWS, ammonia3, group, move, numbers, polar, row

from chb.figlib import FULL, figure, models
from chb.molecule import solid


def stool(c, at, r=0.85):
    x, y = at
    for a in (-30, 90, 210):
        p = polar(0.6 * r, a)
        q = polar(0.95 * r, a)
        c.segment((x + p[0], y + 0.3 * p[1]), (x + q[0], y - 1.35 + 0.3 * q[1]), color=DARK, width=3.2)
    t = np.linspace(0, 2 * math.pi, 49)
    c.path([(x + r * math.cos(a), y + 0.3 * r * math.sin(a) - 0.12) for a in t], closed=True, color=DARK, fill=DARK, width=1.0)
    c.path([(x + r * math.cos(a), y + 0.3 * r * math.sin(a)) for a in t], closed=True, color=DARK, fill=PAPER, width=1.2)


@figure("f7-06-error-table-is-about-the-molecule", size=(FULL, 3.0), kind="drawing",
        alt="Three things in one line: ammonia, trichloromethane and a stool with three legs. From each an arrow leads down to one and the same table, the table of C3v with its nine numbers.")
def error(c):
    page(c, FULL, 3.0)
    ammonia3(c, (28, 20, 0.95, (2.2, 5.7)))
    mol, xyz = read("trichloromethane")
    names = [a.symbol for a in solid(mol)[0].atoms]
    xyz = xyz - xyz[names.index("C")]
    models.molecule(c, mol, 20, 18, scale=0.62, at=(6.73, 5.6), xyz=upright(xyz, xyz[names.index("H")]))
    stool(c, (11.2, 6.2))
    for x, words in ((2.2, "ammonia"), (6.73, "trichloromethane"), (11.2, "a stool")):
        c.text((x, 4.15), words, size="small")
    for x in (2.2, 6.73, 11.2):
        c.arrow((x, 3.85), (6.73 + 0.32 * (x - 6.73), 3.25), color="muted", width=1.4)
    at = numbers(c, 5.4, 2.45, list(ROWS["C3v"].values()), cell=(1.25, 0.62), side=[row(r) for r in ROWS["C3v"]], heads=[move(n, k) for k, n in HEAD["C3v"]])
    c.label((5.4 - 0.62, 2.45 + 0.34), group("C3v"), pos="center")
    assert at(0, 0)

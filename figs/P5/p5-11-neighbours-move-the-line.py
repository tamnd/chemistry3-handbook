"""P5, Chapter 11, fig:pes-neighbours. Four carbon atoms in one molecule and their four lines."""

import math

import numpy as np
from _p5 import GREY, LOST, atom, page, says
from _p5_11 import Axis

from chb.figlib import FULL, figure

LINES = (291.47, 293.19, 295.80, 298.93)


@figure("p5-11-neighbours-move-the-line", size=(FULL, 2.9), kind="spectrum",
        alt="Above, the molecule of ethyl trifluoroacetate from left to right: carbon with three hydrogen atoms, carbon with two hydrogen atoms and one oxygen atom, carbon with two "
            "oxygen atoms, carbon with three fluorine atoms. Below, four lines at 291.47, 293.19, 295.80 and 298.93 electronvolts, joined to these atoms.")
def neighbours(c):
    page(c, FULL, 2.9)
    ax = Axis(c, 0.9, 12.6, 1.25, 290, 300, range(290, 301, 2), 0, "price of the innermost electron of carbon in eV")
    grid = np.linspace(290, 300, 401)
    c.path([(ax(e), 1.25 + 1.3 * sum(math.exp(-((e - p) / 0.22)**2) for p in LINES)) for e in grid], color=LOST, width=1.5)
    y = 5.3
    at = {"a": (2.9, y - 0.25), "b": (4.5, y + 0.25), "o": (6.1, y - 0.25), "c": (7.7, y + 0.25), "d": (9.3, y - 0.25)}
    ends = [("H", 2.3, y + 0.55, "a"), ("H", 2.05, y - 0.4, "a"), ("H", 3.2, y - 1.0, "a"), ("H", 4.15, y + 1.05, "b"), ("H", 4.95, y + 1.05, "b"),
            ("O", 7.7, y + 1.4, "c"), ("F", 9.6, y + 0.65, "d"), ("F", 10.2, y - 0.3, "d"), ("F", 9.05, y - 1.15, "d")]
    for p, q in ("ab", "bo", "oc", "cd"):
        c.segment(at[p], at[q], color=GREY, width=2.2)
    for name, x1, y1, p in ends:
        if name == "O":
            for s in (-0.07, 0.07):
                c.segment((x1 + s, at[p][1]), (x1 + s, y1), color=GREY, width=1.6)
        else:
            c.segment(at[p], (x1, y1), color=GREY, width=2.0)
        atom(c, x1, y1, name, r=0.17 if name == "H" else 0.24)
    atom(c, *at["o"], "O", r=0.24)
    for p, e in zip("abcd", LINES, strict=True):
        atom(c, *at[p], "C", r=0.26)
        c.text((ax(e), 2.6), f"{e:.2f}", pos="above", size="small", color=LOST)
        c.segment((at[p][0] + (0.12 if p in "ad" else 0), at[p][1] - 0.32), (ax(e), 3.1), color="light", width=0.8, dash="dashed")
    says(c, 13.35, 7.0, "measured places, drawn widths")


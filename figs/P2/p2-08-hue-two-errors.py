"""P2, Chapter 8, fig:pro-hue-two-errors. How an error of the hue and an error of the paper go into the answer. Simulated readings."""

from _p2_08 import ACID, BASE

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl

A, B, X, SCATTER, PAPER = (8.5, 196), (9.5, 126), 161, 4, 0.25
SLOPE = (B[1] - A[1]) / (B[0] - A[0])
FOUND = A[0] + (X - A[1]) / SLOPE
assert FOUND == 9.0 and SLOPE == -70 and round(SCATTER / 70, 2) == 0.06


@figure("p2-08-hue-two-errors", size=(FULL, 2.6), kind="graph",
        alt="A line of the hue against the pH falls from 196 at pH 8.5 to 126 at pH 9.5. A level band at 161, four degrees up and down, meets it "
            "at pH 9.0 and gives a narrow band of 0.06 on the axis. A wide band of 0.25 on each side comes from the paper.")
def hue_two_errors(c):
    f = pl.Frame(c, (8.3, 9.7), (115, 205), box=(0, 0, 11.6, 8.0))
    c.polygon([f(FOUND - PAPER, 115), f(FOUND + PAPER, 115), f(FOUND + PAPER, 161), f(FOUND - PAPER, 161)], fill=tint(BASE, 0.75), color=None)
    c.polygon([f(8.3, X - SCATTER), f(FOUND + SCATTER / 70, X - SCATTER), f(FOUND - SCATTER / 70, X + SCATTER), f(8.3, X + SCATTER)],
              fill=tint(ACID, 0.75), color=None)
    c.polygon([f(FOUND - SCATTER / 70, 115), f(FOUND + SCATTER / 70, 115), f(FOUND + SCATTER / 70, X - SCATTER), f(FOUND - SCATTER / 70, X + SCATTER)],
              fill=tint(ACID, 0.75), color=None)
    f.axes(r"\mathrm{pH}", r"\text{hue}", "", r"^\circ", xticks=(8.5, 9.0, 9.5), xticklabels=("8.5", "9.0", "9.5"), yticks=(120, 140, 160, 180, 200),
           over=0.25)
    c.segment(f(*A), f(*B), width=1.6)
    c.points([f(*A), f(*B)], r=3.2)
    c.points([f(FOUND, X)], color=ACID, r=3.4)
    c.text(f(*A), "cup 9", pos="right", gap=6)
    c.text(f(*B), "cup 10", pos="right", gap=6)
    c.text((13.3, 5.4), "the phone: 4 degrees up or down", pos="right", gap=0, color=ACID)
    c.text((13.3, 4.5), "is 0.06 of a step", pos="right", gap=0, color=ACID)
    c.text((13.3, 2.9), "the paper: half a step at best,", pos="right", gap=0, color=BASE)
    c.text((13.3, 2.0), "so 0.25 to each side", pos="right", gap=0, color=BASE)

"""I2, Chapter 10, fig:stb-three-drawings, for @exr:stb-three-drawings. P: hills that cross at 80 percent (wrong). Q: a stair of pure ions.
R: true shares for log K 3.2, 2.0 and 0.9 (made up). The figure does not say which is which."""
import math

from _i2 import STRUT, page
from _i2_10 import HUE, Frame, shares

from chb.figlib import FULL, figure

H = 2.35
MID = (0.6, 2.2, 3.8, 5.4)


def hill(n, x):
    """A hill round MID[n] that has 80 percent half way to its neighbour; the first and the last stay at 100 on their outer side."""
    if (n == 0 and x < MID[0]) or (n == 3 and x > MID[3]):
        return 100.0
    return 100 * 0.8 ** (((x - MID[n]) / 0.8) ** 2)


@figure("i2-10-problem-three-drawings", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three small graphs P, Q and R with four curves each, for 0, 1, 2 and 3 ligands. In P neighbouring hills cross at 80 percent. In Q each "
            "curve is at 100 percent for a while and then jumps to 0, and the next jumps up. In R the hills overlap and cross below 50 percent.")
def three(c):
    page(c, FULL, H)
    logs = [3.2, 2.0, 0.9]
    assert abs(hill(1, 3.0) - 80) < 1e-9 and abs(hill(2, 3.0) - 80) < 1e-9
    for k, name in enumerate("PQR"):
        f = Frame(c, 0.95 + 4.35 * k, 0.8, 4.65 + 4.35 * k, 4.7, (0, 6), (0, 100))
        f.axes((), [0, 50, 100], yl=["0", "50", "100"] if k == 0 else ["", "", ""])
        c.label((f.left + 1.85, 5.45), rf"\mathbf{{{name}}}", pos="center", gap=0)
        for n in range(4):
            if name == "P":
                f.curve(lambda x, n=n: hill(n, x), color=HUE[n], width=1.7)
            elif name == "R":
                f.curve(lambda x, n=n: 100 * shares(logs, 10 ** (x - 5.0))[n], color=HUE[n], width=1.7)
            else:
                a, b = 1.5 * n, 1.5 * (n + 1)
                pts = ([] if n == 0 else [(a, 0)]) + [(a, 100), (b, 100)] + ([] if n == 3 else [(b, 0)])
                c.path([f.at(*p) for p in pts], color=HUE[n], width=1.7)
        spots = {"P": (0.6, 2.2, 3.8, 5.4), "Q": (0.75, 2.25, 3.75, 5.25), "R": (0.5, 2.4, 3.55, 5.5)}[name]
        for n, x in enumerate(spots):
            y = 100 * shares(logs, 10 ** (x - 5.0))[n] if name == "R" and n in (1, 2) else 100
            c.label((f.x(x), f.y(y) + 0.24), str(n), pos="center", gap=0, color=HUE[n], size="footnotesize", tick=True)
    c.text((0.3, 5.45), STRUT + "percent", pos="right", gap=0, color="mutedtext")
    c.text((6.9, 0.3), STRUT + "to the right: more free ligand, in powers of ten", gap=0, color="mutedtext")

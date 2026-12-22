"""P1, Chapter 5, fig:lin-rival-curve. Ångström's four lines, the rule with one free number and the curve of the third degree
with four free numbers. Both pass through the four lines, and they part at the fifth."""

import csv
from pathlib import Path

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

ROWS = list(csv.DictReader(Path("data/P1/balmer-1885/extract/lines.csv").read_text(encoding="utf-8").splitlines()))
LINES = {int(r["m"]): round(float(r["wavelength_1e-7mm"]) / 10, 3) for r in ROWS
         if r["observer"] == "Ångström" and r["element"] == "H"}
VOGEL = next(round(float(r["wavelength_1e-7mm"]) / 10, 3) for r in ROWS
             if r["observer"] == "Vogel" and r["element"] == "H" and int(r["m"]) == 7)
assert LINES == {3: 656.210, 4: 486.074, 5: 434.010, 6: 410.12} and VOGEL == 396.9
END = sum(w * (1 - 4 / n ** 2) for n, w in LINES.items()) / 4


def rule(n):
    return END * n * n / (n * n - 4)


def curve(x):
    """The curve of the third degree through the four lines (Lagrange)."""
    total = 0.0
    for a, w in LINES.items():
        k = w
        for b in LINES:
            if b != a:
                k *= (x - b) / (a - b)
        total += k
    return total


assert round(END, 3) == 364.559 and round(rule(7), 2) == 396.96 and round(curve(7), 1) == 324.5


@figure("p1-05-rival-curve", size=(WIDE, 2.7), kind="graph",
        alt="A graph of the wavelength against the whole number n. Four points at n = 3, 4, 5 and 6 fall from 656 to 410 "
            "nanometres. A solid line, the rule of Balmer, passes through them and goes on to 397 at n = 7. A dashed "
            "line, the curve with four free numbers, passes through them too and drops to 324.5 at n = 7. An open "
            "circle, the line that Vogel measured, lies on the solid line.")
def rival_curve(c):
    f = ph.Frame(c, (2.6, 7.6), (280, 700), box=(0, 0, 9.2, 4.6))
    f.axes("", "", xticks=(3, 4, 5, 6, 7), yticks=(300, 400, 500, 600, 700))
    c.text((0.1, 4.95), "wavelength in nm", pos="right", gap=6)
    c.text(f(7.6, 280), "n", pos="right", gap=6)
    f.curve(rule, 2.88, 7.5, color="accent", width=1.4, n=200)
    f.curve(curve, 2.88, 7.08, color="ink", width=1.1, dash="dashed", n=200)
    c.points([f(n, w) for n, w in LINES.items()], color="ink", r=2.6)
    c.circle(f(7, VOGEL), 0.13, color="ink", width=1.0, fill="#FFFFFF")
    c.points([f(7, curve(7))], color="ink", r=1.8)
    c.text(f(7, VOGEL + 14), "Vogel: 396.9", pos="above", gap=5, size="footnotesize")
    c.text(f(6.9, 318), "324.5", pos="left", gap=8, size="footnotesize")
    c.text(f(4.05, 545), "both pass through the four lines of Ångström", pos="right", gap=0, size="footnotesize")

"""E1, Chapter 5, fig:tea-plane. Strength and yield of four invented cups."""

from _e1_05 import AMBER, BLUE, GREEN, HARD, page, say

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CUPS = {"A": (15, 250, 3.15, HARD, "15 g of powder"), "B": (25, 250, 5.25, AMBER, "25 g of powder"), "C": (15, 250, 2.25, BLUE, "15 g, off too early"),
        "D": (10, 250, 2.10, GREEN, "10 g of powder")}
AT = {n: (100 * d / w, 100 * d / g) for n, (g, w, d, _, _) in CUPS.items()}
assert {n: (round(a, 2), round(b)) for n, (a, b) in AT.items()} == {"A": (1.26, 21), "B": (2.10, 21), "C": (0.90, 15), "D": (0.84, 21)}


@figure("e1-05-strength-and-yield", size=(FULL, 2.6), kind="graph",
        alt="A plane with the strength in percent across and the yield in percent upward. A is at 1.26 and 21, B at 2.10 and 21, C at 0.90 and 15, and D at 0.84 and 21.")
def plane(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0, 2.5), (10, 30), box=(1.2, 0.95, 9.9, 5.7))
    f.axes("", "", yticks=(10, 15, 20, 25, 30), xticks=(0, 0.5, 1, 1.5, 2, 2.5), xticklabels=("0", "0.5", "1.0", "1.5", "2.0", "2.5"))
    say(c, 1.4, 6.25, "yield in percent", pos="right")
    say(c, 10.1, 0.95, "strength in percent", pos="right")
    for n, (g, w, d, colour, words) in CUPS.items():
        p = f(*AT[n])
        c.circle(p, 0.13, color=colour, width=0.8, fill=colour)
        if n == "A":
            say(c, p[0], p[1] - 0.4, rf"\textbf{{{n}}}, {words}")
        else:
            say(c, p[0] + (0 if n == "D" else 0.28), p[1] + (0.4 if n == "D" else 0.22), rf"\textbf{{{n}}}, {words}", pos="center" if n == "D" else "right")

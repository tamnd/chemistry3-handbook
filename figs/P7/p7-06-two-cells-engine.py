"""P7, Chapter 6, fig:ent-two-cells-engine. A warm cell and a cold cell joined against each other are a heat engine."""

from _p7 import STRUT, liquid, page, vessel
from _p7_06 import F, POINTS, say

from chb.figlib import FULL, figure

WORK = F * (POINTS[20] - POINTS[30]) / 1e6
TAKEN = WORK / (10 / 303.15)
assert (round(WORK, 2), round(TAKEN, 1), round(TAKEN - WORK, 1)) == (0.63, 19.1, 18.5)


@figure("p7-06-two-cells-engine", size=(FULL, 3.0), kind="apparatus",
        alt="Two water baths, the left one at 20 and the right one at 30 degrees Celsius. In each stands a box with a cell. The cells are joined by two wires, and the upper wire goes through a motor "
            "with 0.63 kilojoules of work. An arrow of 19.1 kilojoules goes from the warm bath into its cell. An arrow of 18.5 kilojoules goes from the cold cell into its bath.")
def engine(c):
    page(c, FULL, 3.0)
    for x, t, volts, words in ((0.5, 20, POINTS[20], "runs forward"), (8.2, 30, POINTS[30], "runs backward")):
        liquid(c, x, 0.9, x + 4.8, 4.6, 0.9 if t == 20 else 0.8)
        vessel(c, x, 0.9, x + 4.8, 5.0)
        c.rounded_rect(x + 1.5, 1.9, x + 3.3, 3.9, 0.12, width=1.1, fill="#FFFFFF")
        c.text((x + 2.4, 3.3), STRUT + "cell")
        c.text((x + 2.4, 2.55), STRUT + f"{volts:.1f} mV")
        c.text((x + 2.4, 0.45), STRUT + f"bath of {t} °C: {words}")
    for p, q, r in ((1.9, 11.2, 6.6), (2.9, 10.2, 5.6)):
        c.path([(p + 0.4, 3.9), (p + 0.4, r), (q - 0.4 + 0.3, r), (q - 0.1, 3.9)], width=1.0)
    c.circle((6.73, 6.6), 0.42, width=1.1, fill="#FFFFFF")
    c.text((6.73, 6.6), "M")
    say(c, (6.73, 7.15), "work: 0.63 kJ", pos="above", gap=0)
    c.arrow((1.9, 2.9), (0.75, 2.9), width=2.2, color="accent")
    say(c, (1.25, 2.3), "18.5 kJ", pos="center", gap=0, color="accent")
    c.arrow((12.75, 2.9), (11.6, 2.9), width=2.2, color="accent")
    say(c, (12.2, 2.3), "19.1 kJ", pos="center", gap=0, color="accent")

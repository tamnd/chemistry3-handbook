"""P5, Chapter 11, fig:pes-level-against-price. Water: minus the computed level against the measured price."""

from _p5 import GREY, LOST, STRUT, measured, page
from _p5_11 import Axis

from chb.figlib import FULL, figure

LEVELS = ((36.61, 32.4, r"$2\mathrm{a_1}$"), (19.30, 18.7, r"$1\mathrm{b_2}$"), (15.72, 14.8, r"$3\mathrm{a_1}$"), (13.73, 12.6, r"$1\mathrm{b_1}$"))


@figure("p5-11-level-against-price", size=(FULL, 3.1), kind="graph",
        alt="Minus the computed level against the measured price, both from 10 to 40 electronvolts. A straight line marks equal values. Four points for water lie above it: "
            "32.4 and 36.61, 18.7 and 19.30, 14.8 and 15.72, 12.6 and 13.73.")
def level(c):
    page(c, FULL, 3.1)
    ax = Axis(c, 2.2, 8.2, 1.2, 10, 40, (10, 20, 30, 40), 0, "measured price in eV")

    def y(e):
        return 1.2 + 6.0 * (e - 10) / 30

    c.arrow((2.2, 1.2), (2.2, 7.5), width=1.0)
    for e in (10, 20, 30, 40):
        c.segment((2.1, y(e)), (2.2, y(e)), width=0.8)
        c.text((2.1, y(e)), f"{e}", pos="left", size="small", gap=2)
    c.text((0.3, 7.65), STRUT + r"minus the level in eV", pos="right", color="ink", gap=0)
    c.segment((ax(10), y(10)), (ax(40), y(40)), color=GREY, width=1.0, dash="dashed")
    c.text((ax(37), y(36.2)), STRUT + "both equal", pos="right", color="mutedtext")
    for up, price, name in LEVELS:
        c.segment((ax(price), y(price)), (ax(price), y(up)), color=LOST, width=1.4)
        measured(c, [(ax(price), y(up))], LOST, r=0.09)
        c.text((ax(price) + 0.1, y(price) - 0.05), name, pos="below right")
    c.text((9.0, 4.6), STRUT + "orbital", pos="right", color="mutedtext", gap=0)
    c.text((11.0, 4.6), STRUT + "too much by", pos="right", color="mutedtext", gap=0)
    for k, (up, price, name) in enumerate(LEVELS):
        c.text((9.0, 4.0 - 0.55 * k), name, pos="right", gap=0)
        c.text((11.0, 4.0 - 0.55 * k), f"{up - price:.1f} eV", pos="right", gap=0)

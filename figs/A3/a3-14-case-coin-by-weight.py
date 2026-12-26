"""A3, Chapter 14: case coin by weight."""

from _a3_14 import ANALYTE, DISTURB, GREY, WRONG, Graph, page, words
from chb.figlib import FULL, figure


@figure("a3-14-case-coin-by-weight", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="An axis of density from 6.5 to 9.5 grams per cubic centimetre. Lines stand at iron 7.87, nickel 8.90, the alloy 8.93 "
            "and copper 8.96. A dot at 7.26 with a bar from 6.84 to 7.68 is what the kitchen finds for a coin of the alloy. A "
            "dashed arrow goes from the dot to the line of the alloy.")
def case_coin_by_weight(c):
    page(c, FULL, 2.3)
    g = Graph(c, (6.5, 9.5), (0, 1), (0.6, 1.25, 12.3, 3.3), [6.5, 7, 7.5, 8, 8.5, 9, 9.5], [], "density, g/cm³", "")
    for v, t, dy, dash in ((7.87, "iron 7.87", 0.3, "solid"), (8.90, "nickel 8.90", 0.3, "solid"), (8.93, "alloy 8.93", 0.0, "dashed"), (8.96, "copper 8.96", 0.3, "dotted")):
        x = g(v, 0)[0]
        c.segment((x, 1.25), (x, 4.5), color=GREY if t[0] != "a" else ANALYTE, width=1.3, dash=dash)
        words(c, x + {"n": -0.15, "c": 0.15}.get(t[0], 0), 4.8 + (0.42 if t[0] == "a" else 0), t, "ink" if t[0] != "a" else ANALYTE, {"n": "left", "c": "right"}.get(t[0], "center"))
    a, b, m = g(7.26 - 0.42, 0.4), g(7.26 + 0.42, 0.4), g(7.26, 0.4)
    c.segment(a, b, color=DISTURB, width=2.2)
    for p in (a, b):
        c.segment((p[0], p[1] - 0.13), (p[0], p[1] + 0.13), color=DISTURB, width=1.6)
    c.circle(m, 0.13, fill=DISTURB, color="white", width=0.6, layer=4)
    c.arrow((m[0], m[1] + 0.75), (g(8.92, 0)[0], m[1] + 0.75), color=WRONG, width=1.3, dash="dashed")
    words(c, g(8.38, 0)[0], m[1] + 1.1, "error of the shape", WRONG)
    words(c, m[0], m[1] - 0.5, "kitchen: 7.26 ± 0.42", DISTURB)

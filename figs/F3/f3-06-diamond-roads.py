"""F3, Chapter 6, fig:prp-diamond-roads. From graphite to diamond: two heats as inputs, or the ratio and one heat."""

from math import hypot

from _f3_06 import GRAPHITE, LEVELS, READ, SPREAD, U_DIAMOND, U_GRAPHITE, U_LEVELS, block

from chb.figlib import FULL, figure

RATIO, U_RATIO = 1.004820, 0.000216
P_RATIO, P_GRAPHITE = U_RATIO * GRAPHITE, (RATIO - 1) * U_GRAPHITE
U_AGAIN = hypot(P_RATIO, P_GRAPHITE)
assert f"{(RATIO - 1) * GRAPHITE:.3f} {P_RATIO:.3f} {P_GRAPHITE:.4f} {U_AGAIN:.3f} {LEVELS:.3f}" == "1.896 0.085 0.0002 0.085 1.896"
assert f"{hypot(0.085, U_GRAPHITE):.3f}" == "0.096" and U_DIAMOND == 0.096

SHEETS = {"two heats": (("heat of diamond", U_DIAMOND, READ, "0.096"), ("heat of graphite", U_GRAPHITE, READ, "0.045"), ("difference", U_LEVELS, SPREAD, "0.106")),
          "a ratio and one heat": (("ratio of the heats", P_RATIO, READ, "0.085"), ("heat of graphite", P_GRAPHITE, READ, "0.0002"),
                                   ("difference", U_AGAIN, SPREAD, "0.085"))}


@figure("f3-06-diamond-roads", size=(FULL * 0.9, 1.75), panels=2, cols=2, kind="graph",
        alt="Horizontal bars in kilojoules per mole. With two heats: diamond 0.096, graphite 0.045, difference 0.106. With the ratio of the heats and one "
            "heat: ratio 0.085, graphite 0.0002, which is only a line, and difference 0.085.")
def diamond_roads(cs):
    for c, (words, rows) in zip(cs, SHEETS.items(), strict=True):
        for i, (name, v, colour, t) in enumerate(rows):
            y = -0.85 * i - (0.2 if i == 2 else 0)
            c.text((-0.2, y), name, pos="left", gap=0)
            block(c, 0, y - 0.27, max(30 * v, 0.03), 0.54, colour)
            c.text((30 * v + 0.15, y), t, pos="right", gap=0, color=colour)
        c.segment((0, 0.45), (0, -2.35), width=0.9)
        c.segment((-3.4, -2.35), (4.5, -2.35), color="white", width=0.1)
        c.caption = words

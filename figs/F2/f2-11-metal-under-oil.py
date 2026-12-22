"""F2, Chapter 11, fig:air-under-oil. A piece of a soft metal in air and under a clear oil. Not to scale: the molecules are drawn large."""

from _f2_11 import GLASS, METAL, OIL, STEEL, dot, tint

from chb.figlib import FULL, figure


def jar(c, x, oil):
    if oil:
        c.polygon([(x, 0.6), (x + 4.4, 0.6), (x + 4.4, 3.35), (x, 3.35)], fill=tint(OIL, 0.7), color=None)
        c.segment((x, 3.35), (x + 4.4, 3.35), color=OIL, width=1.0)
    c.path([(x + 0.3, 5.1), (x, 4.75), (x, 0.6), (x + 4.4, 0.6), (x + 4.4, 4.75), (x + 4.1, 5.1)], color=GLASS, width=1.8)
    c.rounded_rect(x + 0.15, 5.05, x + 4.25, 5.5, 0.08, fill=tint(STEEL, 0.4), color=STEEL, width=0.9)
    piece = [(x + 1.3, 0.72), (x + 3.1, 0.72), (x + 3.25, 1.5), (x + 1.5, 1.65)]
    if not oil:
        c.polygon([(x + 1.05, 0.62), (x + 3.35, 0.62), (x + 3.55, 1.72), (x + 1.28, 1.9)], fill="#F3F1EC", color="muted", width=0.8)
        c.path([(x + 3.45, 1.4), (x + 4.75, 2.0)], color="muted", width=0.6)
        c.text((x + 4.75, 2.1), "a pale", pos="right", gap=2)
        c.text((x + 4.75, 1.65), "crust", pos="right", gap=2)
    c.polygon(piece, fill=tint(METAL, 0.25), color=STEEL, width=0.9)


@figure("f2-11-metal-under-oil", size=(FULL, 2.45), kind="drawing",
        alt="Two closed jars with a piece of metal. (a) Air around the metal: molecules of oxygen and water touch it, and a pale crust covers it. (b) The metal lies under a clear oil: most "
            "molecules of oxygen and water are above the oil, one of oxygen is on its way through it, and the metal is still grey and clean.")
def under_oil(c):
    c.view(0, 13.4, 0, 6.2)
    jar(c, 0.2, False)
    jar(c, 6.4, True)
    for p, k in (((0.95, 1.5), "O2"), ((2.2, 2.45), "H2O"), ((4.15, 0.95), "O2"), ((0.8, 3.1), "O2"), ((3.2, 2.9), "O2"), ((1.8, 3.9), "O2"), ((4.0, 4.2), "H2O")):
        dot(c, p, k, r=0.17)
    for p, k in (((7.1, 4.0), "O2"), ((8.2, 4.5), "O2"), ((9.1, 3.85), "H2O"), ((10.1, 4.35), "O2"), ((9.3, 2.6), "O2")):
        dot(c, p, k, r=0.17)
    c.arrow((9.3, 2.35), (9.0, 1.85), width=0.9)
    c.text((2.4, 0.15), "(a) in the air of the jar", gap=0)
    c.text((8.6, 0.15), "(b) under oil", gap=0)
    c.path([(11.3, 2.45), (9.7, 2.6)], color="muted", width=0.6)
    c.text((11.3, 2.7), "one gets", pos="right", gap=2)
    c.text((11.3, 2.25), "through", pos="right", gap=2)
    c.text((11.6, 5.0), "oxygen", pos="right", gap=8)
    dot(c, (11.6, 5.0), "O2", r=0.17)
    c.text((11.6, 4.4), "water", pos="right", gap=8)
    dot(c, (11.6, 4.4), "H2O", r=0.17)

"""F2, Chapter 3, fig:eha-full-hood. A hood that is nearly empty and a hood that is used as a cupboard."""

from _f2_03 import LIQUID, STEEL, air, bottle, flask, hood, vapour

from chb.figlib import FULL, figure, tint


@figure("f2-03-full-hood", size=(FULL, 2.5), kind="drawing",
        alt="Two hoods from the side. (a) One flask stands inside; arrows of air go through both slots of the baffle. (b) Boxes and bottles stand in front of the lower slot; "
            "only the upper slot has an arrow, the air near the floor turns round before the bottles, and dots of vapour are in the opening.")
def full(c):
    c.view(0, 13.4, 0, 6.3)
    s = 0.92
    for i in (0, 1):
        at = (2.4 + 6.4 * i, 0.8)
        hood(c, at, s, sash=1.7, duct=0.5)
        c.text((at[0] - 1.8, 5.75), "(a)" if i == 0 else "(b)", gap=0)
        air(c, at, s, [(-1.6, 1.25), (0.2, 1.3), (1.2, 2.0), (1.55, 3.0), (1.6, 3.9), (1.95, 4.25), (2.4, 4.5), (2.42, 4.95)])
        if i == 0:
            air(c, at, s, [(-1.6, 0.4), (0, 0.33), (1.4, 0.24), (2.5, 0.18), (2.9, 0.5), (2.92, 2.4), (2.75, 4.2), (2.6, 4.95)])
            flask(c, (at[0] + 1.3, at[1]))
            vapour(c, (at[0] + 1.3, at[1] + 0.8), [(0.05, 0.08), (0.2, 0.25), (0.15, 0.5), (0.4, 0.7), (0.3, 1.0)])
        else:
            c.polygon([(at[0] + 1.75, at[1]), (at[0] + 2.32, at[1]), (at[0] + 2.32, at[1] + 1.0), (at[0] + 1.75, at[1] + 1.0)], fill=tint(STEEL, 0.6), width=0.9)
            for x, h, colour in ((0.75, 0.8, LIQUID), (1.15, 1.0, "#3E7D4F"), (1.53, 0.85, STEEL)):
                bottle(c, (at[0] + x, at[1]), 0.34, h, colour)
            for x, colour in ((1.9, "#3E7D4F"), (2.18, LIQUID)):
                bottle(c, (at[0] + x, at[1] + 1.0), 0.24, 0.6, colour)
            air(c, at, s, [(-1.6, 0.35), (-0.4, 0.35), (0.3, 0.35), (0.55, 0.65), (0.25, 0.95), (-0.15, 0.8), (-0.75, 0.85)], colour=LIQUID, width=1.1)
            vapour(c, at, [(0.75, 0.95), (0.6, 1.1), (0.35, 0.72), (0.1, 0.95), (-0.25, 0.95), (-0.55, 0.65)])

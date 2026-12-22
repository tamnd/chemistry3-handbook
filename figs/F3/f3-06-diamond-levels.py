"""F3, Chapter 6, fig:prp-diamond-levels. The heats of burning of diamond and graphite, to scale and 200 times larger."""

from _f3_06 import DIAMOND, GRAPHITE, LEVELS, MEAN, READ, SPREAD, U_DIAMOND, U_GRAPHITE

from chb.figlib import FULL, figure, tint


@figure("f3-06-diamond-levels", size=(FULL * 0.9, 3.0), panels=2, cols=2, kind="energy-profile",
        alt="Two panels. On the left two long arrows go down from two levels, which can hardly be told apart, to carbon dioxide: 395.343 kilojoules in "
            "a mole for diamond, 393.447 for graphite. On the right the two upper levels, 200 times larger: diamond 1.896 above graphite, and each "
            "level is a band.")
def diamond_levels(cs):
    c, z = cs
    k = 6.0 / 395.343
    for x, h, colour, name in ((1.2, DIAMOND, MEAN, "diamond"), (4.4, GRAPHITE, READ, "graphite")):
        c.segment((x - 1.0, h * k), (x + 1.0, h * k), color=colour, width=1.8)
        c.arrow((x, h * k), (x, 0.05), color=colour, width=1.3)
        c.text((x, 6.45), name, color=colour)
        c.text((x + 0.2, 3.0), f"{h:.3f}", pos="right", gap=0, color=colour)
    c.segment((-0.1, 0), (5.7, 0), width=1.8)
    c.text((2.8, -0.5), "carbon dioxide")
    c.text((2.8, 7.2), "heat given, in kJ/mol")
    c.caption = "to scale"
    big = 200 * k             # 200 times the scale of the first panel
    base = 0.6
    for h, u, colour, name in ((0, U_GRAPHITE, READ, "graphite"), (LEVELS, U_DIAMOND, MEAN, "diamond")):
        y = base + h * big
        z.polygon([(0, y - u * big), (3.4, y - u * big), (3.4, y + u * big), (0, y + u * big)], color=None, fill=tint(colour, 0.55))
        z.segment((0, y), (3.4, y), color=colour, width=1.4)
        z.text((3.6, y), f"{name}, ±{u:.3f}", pos="right", gap=0, color=colour)
    z.arrow((1.7, base + 0.13), (1.7, base + LEVELS * big - 0.25), color=SPREAD, width=1.2)
    z.arrow((1.7, base + LEVELS * big - 0.25), (1.7, base + 0.13), color=SPREAD, width=1.2)
    z.text((1.9, base + LEVELS * big / 2), "1.896", pos="right", gap=0, color=SPREAD)
    z.segment((0, -0.5), (0, -0.5), width=0.1)
    z.text((2.8, 7.2), "the top, 200 times larger")
    z.caption = "the gap"

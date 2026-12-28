"""T4, Chapter 10, fig:ole-check-who-pays-the-metal. Four glasses with water, each with other helpers, and each one gets ethene."""

from _t4_10 import GOOD, GREY, METAL, OXY, W92, arrow, f, figure, tint, words

H = 2.7
GLASS = [("A", ["PdCl2"], False), ("B", ["CuCl2"], True), ("C", ["PdCl2", "CuCl2"], False), ("D", ["PdCl2", "CuCl2"], True)]


@figure("t4-10-check-who-pays-the-metal", size=(W92, H), kind="drawing",
        alt="Four glasses with water. A holds palladium chloride. B holds copper chloride and gets air. C holds palladium chloride and copper chloride, "
            "without air. D holds palladium chloride and copper chloride and gets air. An arrow with ethene goes into each glass.")
def views(c):
    c.view(0, 2.54 * W92, 0, 2.54 * H)
    for k, (name, salts, air) in enumerate(GLASS):
        x = 1.6 + 2.98 * k
        c.polygon([(x - 0.95, 1.15), (x + 0.95, 1.15), (x + 0.95, 3.35), (x - 0.95, 3.35)], fill=tint(METAL, 0.85), color=tint(METAL, 0.85), width=0.5)
        c.path([(x - 1.0, 4.1), (x - 1.0, 1.1), (x + 1.0, 1.1), (x + 1.0, 4.1)], color="ink", width=1.4)
        for j, s in enumerate(salts):
            c.text((x, 2.25 + 0.32 * (len(salts) - 1) - 0.64 * j), f(s), pos="center", gap=0)
        arrow(c, [(x - 0.4, 5.25), (x - 0.4, 3.6)], colour=GOOD, width=1.5)
        words(c, x - 0.5, 5.55, "ethene", colour=GOOD)
        if air:
            arrow(c, [(x + 0.5, 5.25), (x + 0.5, 3.6)], colour=OXY, width=1.5)
            words(c, x + 0.6, 5.55, "air", colour=OXY)
        words(c, x, 0.6, name)
    words(c, 0.3, 6.35, "Each glass contains water.", pos="right", colour=GREY)

"""P6, Chapter 14, fig:top-light-heavy. The lowest states of H2 and D2, and what is left of the difference at the top."""

from _p6_14 import FULL, GREY, MANY, page, SMALL, sqrt, WAY, words

from chb.figlib import figure


@figure("p6-14-light-and-heavy", size=(FULL, 3.3), kind="energy-profile",
        alt="Left a narrow valley with two levels, H2 at 26.0 and D2 at 18.5 kilojoules per mole above the floor. Right a flatter "
        "hollow at the top with the same two atoms, whose levels are only half as far apart. The arrow of H2 from level to level "
        "is shorter than the one of D2.")
def f(c):
    page(c, FULL, 3.3)
    low = {"H": 25.96, "D": 18.45}
    unit, floor, top = 0.075, 1.1, 46.0
    lift = (low["H"] - low["D"]) / 2                                         # half of the difference is left
    over = {"H": 5.0 + lift, "D": 5.0}
    at = lambda e: floor + unit * e
    for x, wide, base, high in ((2.6, 1.5, 0.0, 42.0), (10.6, 1.9, top, 26.0)):
        c.path([(x + wide * i / 20, at(base + high * (i / 20) ** 2)) for i in range(-20, 21)], width=1.8)
    for name, color, tex, xa, dy in (("H", WAY, "H$_2$", 7.6, 0.0), ("D", MANY, "D$_2$", 5.9, 0.0)):
        y, z = at(low[name]), at(top + over[name])
        half, wide = 1.5 * sqrt(low[name] / 42.0), 1.9 * sqrt(over[name] / 26.0)
        c.segment((2.6 - half, y), (2.6 + half, y), color=color, width=2.0)
        c.segment((2.6 + half, y), (xa + 0.2, y), color=color, width=0.7, dash="dashed")
        c.segment((10.6 - wide, z), (10.6 + wide, z), color=color, width=2.0)
        c.segment((xa - 0.2, z), (10.6 - wide, z), color=color, width=0.7, dash="dashed")
        c.arrow((xa, y), (xa, z), color=color, width=1.8)
        words(c, 0.95, y, tex, pos="left", color=color)
        words(c, xa + 0.15, (y + z) / 2, tex, pos="right", color=color)
        words(c, 12.0, z + (0.12 if name == "H" else -0.12), tex, pos="right", color=color)
    c.segment((1.3, floor), (3.9, floor), color=GREY, width=0.8, dash="dashed")
    words(c, 2.6, 0.7, "floor of the valley", size=SMALL, color=GREY)
    words(c, 4.25, at(low["H"]) + 0.3, "26.0", pos="right", size=SMALL, color=WAY)
    words(c, 4.25, at(low["D"]) - 0.3, "18.5 kJ/mol", pos="right", size=SMALL, color=MANY)
    words(c, 10.6, at(top) - 0.4, "the top (invented)", size=SMALL, color=GREY)
    words(c, 9.6, 2.6, "half of the difference is left:", pos="center", size=SMALL)
    words(c, 9.6, 2.05, "the hill of H$_2$ is 3.8 kJ/mol lower", pos="center", size=SMALL)
    assert f"{low['H'] - low['D'] - lift:.1f}" == "3.8"

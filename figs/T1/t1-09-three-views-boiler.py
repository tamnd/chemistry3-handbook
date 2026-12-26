"""T1, Chapter 9, opening. A boiler in three views: the thing, the molecules, the account."""

from _t1_09 import ENERGY, FULL, GREY, MASS, METAL, SMOKE, WATER, arrow, boiler, figure, level, page, panel, rect, tint, words

from chb.figlib import particles as pt

H = 2.75


@figure("t1-09-three-views-boiler", size=(FULL, H), kind="three-views",
        alt="Three views of a boiler. What you see: a box with flames, gas and air go in, smoke goes out by a pipe, and cold water comes out warm. What the molecules do: one methane and two oxygen become one carbon dioxide and two water, and two nitrogen stay as they are. What the account says: the gas and the air stand high, the smoke stands lower, and the difference is the heat for the water.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 4.4, 6.85, "What you see")
    p = boiler(c, 1.35, 1.6, 1.8, 2.3)
    rect(c, p["top"][0] - 0.17, p["top"][1], p["top"][0] + 0.17, 5.0, fill=tint(METAL, 0.5))
    arrow(c, [(p["top"][0], 5.05), (p["top"][0], 5.75)], "gone")
    words(c, p["top"][0] + 0.25, 5.35, "smoke", pos="right", colour=SMOKE)
    arrow(c, [(0.35, p["left"][1]), (1.3, p["left"][1])], "mass")
    words(c, 0.95, 1.2, "gas and air{}", colour=MASS)
    arrow(c, [(4.2, p["in"][1]), (3.2, p["in"][1])], colour=WATER)
    arrow(c, [(3.2, p["out"][1]), (4.2, p["out"][1])], colour=ENERGY)
    words(c, 3.75, p["in"][1] - 0.3, "cold", colour=WATER)
    words(c, 3.75, p["out"][1] + 0.3, "warm", colour=ENERGY)
    words(c, 2.25, 0.5, "It warms water.")

    panel(c, 4.55, 0.1, 8.95, 6.85, "What the molecules do")
    pt.molecule(c, (5.35, 5.35), "CH4", r=0.24)
    pt.molecule(c, (6.75, 5.6), "O2", r=0.24, turn=20)
    pt.molecule(c, (8.05, 5.2), "O2", r=0.24, turn=-40)
    pt.molecule(c, (5.6, 4.3), "N2", r=0.24, turn=70)
    pt.molecule(c, (7.4, 4.35), "N2", r=0.24, turn=10)
    c.arrow((6.75, 3.95), (6.75, 3.2), width=1.2)
    pt.molecule(c, (5.55, 2.65), "CO2", r=0.24, turn=15)
    pt.molecule(c, (7.05, 2.75), "H2O", r=0.24, turn=0)
    pt.molecule(c, (8.25, 2.45), "H2O", r=0.24, turn=120)
    pt.molecule(c, (5.7, 1.45), "N2", r=0.24, turn=-20)
    pt.molecule(c, (7.6, 1.45), "N2", r=0.24, turn=50)
    words(c, 6.75, 0.5, "N₂ only looks on.")

    panel(c, 9.1, 0.1, 13.35, 6.85, "What the account says")
    c.arrow((9.55, 1.1), (9.55, 5.9), width=1.0)
    words(c, 9.65, 5.85, "enthalpy", pos="right", colour="mutedtext")
    level(c, 9.9, 12.0, 5.2)
    words(c, 10.95, 4.9, "gas and air")
    level(c, 9.9, 12.0, 1.9)
    words(c, 10.95, 1.6, "smoke, warm")
    arrow(c, [(12.5, 5.2), (12.5, 1.9)], "energy")
    c.segment((12.05, 5.2), (12.8, 5.2), color=GREY, width=0.6, dash="dashed")
    c.segment((12.05, 1.9), (12.8, 1.9), color=GREY, width=0.6, dash="dashed")
    words(c, 12.3, 3.55, ["heat for", "the water"], pos="left", colour=ENERGY)
    words(c, 11.2, 0.5, "It counts the step.")

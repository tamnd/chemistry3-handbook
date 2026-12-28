"""T4, Chapter 4, opening. The synthesis of ammonia in three views."""

from _t4_04 import ENERGY, FULL, MASS, STEEL, arrow, figure, iron, level, page, panel, pt, rect, tint, words

H = 2.75


@figure("t4-04-three-views-of-the-synthesis", size=(FULL, H), kind="three-views",
        alt="Three views of the synthesis. What you see: a steel tower as tall as a house, with gas in at the top and out below. What the molecules do: one nitrogen and three hydrogen on iron become two ammonia. What the account says: half a mole of nitrogen and one and a half of hydrogen become one mole of ammonia, two moles become one, and 46 kilojoules come out.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 4.4, 6.85, "What you see")
    c.rounded_rect(1.95, 1.3, 2.75, 5.2, 0.3, color=STEEL, width=1.6, fill=tint(STEEL, 0.6))
    c.polygon([(0.55, 1.3), (1.5, 1.3), (1.5, 2.2), (1.03, 2.65), (0.55, 2.2)], fill=tint("#B45309", 0.8), color="ink", width=0.9)
    rect(c, 0.72, 1.62, 0.95, 1.9, width=0.6, fill="#ffffff")
    c.segment((0.3, 1.3), (4.2, 1.3), width=1.0)
    arrow(c, [(3.8, 4.9), (2.8, 4.9)], "mass")
    arrow(c, [(2.8, 1.75), (3.8, 1.75)], "mass")
    words(c, 3.45, 5.55, "N₂ and 3 H₂", colour=MASS)
    words(c, 3.5, 2.3, ["some", "ammonia"], colour=MASS)
    words(c, 2.25, 0.4, "A tower of thick steel.")

    panel(c, 4.55, 0.1, 8.95, 6.85, "What the molecules do")
    pt.molecule(c, (5.2, 5.35), "N2", r=0.24, turn=20)
    for x, t in ((6.2, 70), (7.2, 10), (8.2, 50)):
        pt.molecule(c, (x, 5.35), "H2", r=0.24, turn=t)
    c.arrow((6.75, 4.85), (6.75, 4.2), width=1.2)
    iron(c, 5.2, 3.75, 9)
    c.arrow((6.75, 3.0), (6.75, 2.4), width=1.2)
    for x, t in ((5.9, 10), (7.6, 70)):
        pt.molecule(c, (x, 1.6), "NH3", r=0.24, turn=t)
    words(c, 6.75, 0.4, "Iron takes them apart.")

    panel(c, 9.1, 0.1, 13.35, 6.85, "What the account says")
    c.arrow((9.55, 1.4), (9.55, 5.9), width=1.0)
    words(c, 9.65, 5.85, "enthalpy", pos="right", colour="mutedtext")
    level(c, 9.9, 11.7, 4.9)
    words(c, 10.8, 5.25, "½ N₂, 1½ H₂")
    level(c, 9.9, 11.7, 2.1)
    words(c, 10.8, 1.75, "NH₃")
    arrow(c, [(12.1, 4.9), (12.1, 2.15)], "energy")
    words(c, 12.3, 3.5, ["46 kJ", "come", "out"], pos="right", colour=ENERGY)
    words(c, 11.2, 0.85, "2 mol become 1 mol.")
    words(c, 11.2, 0.4, "It gives heat.")

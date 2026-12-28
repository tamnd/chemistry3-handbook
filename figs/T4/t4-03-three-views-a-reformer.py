"""T4, Chapter 3, opening. The making of synthesis gas in three views."""

from _t4_03 import ENERGY, FULL, H_REF, MASS, NICKEL, arrow, figure, furnace, level, page, panel, pt, rect, tint, words

H = 2.75


@figure("t4-03-three-views-a-reformer", size=(FULL, H), kind="three-views",
        alt="Three views of a reformer. What you see: a furnace with flames between upright tubes, gas and steam go in at the top, hot gas comes out below. What the molecules do: one methane and one water at a nickel surface become one carbon monoxide and three hydrogen. What the account says: two moles become four, and 206 kilojoules go in for each mole of methane.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 4.4, 6.85, "What you see")
    xs = furnace(c, 0.5, 2.1, 4.0, 4.6)
    for x in xs:
        arrow(c, [(x, 5.55), (x, 4.98)], "mass")
        arrow(c, [(x, 1.75), (x, 1.2)], "mass")
    words(c, 2.25, 5.85, "methane and steam", colour=MASS)
    words(c, 2.25, 0.85, "hot gas", colour=MASS)
    words(c, 2.25, 0.4, "Tubes in a fire.")

    panel(c, 4.55, 0.1, 8.95, 6.85, "What the molecules do")
    pt.molecule(c, (5.8, 5.5), "CH4", r=0.24, turn=20)
    pt.molecule(c, (7.6, 5.4), "H2O", r=0.24, turn=30)
    c.arrow((6.75, 4.95), (6.75, 4.2), width=1.2)
    rect(c, 4.95, 3.5, 8.55, 3.95, colour=NICKEL, fill=tint(NICKEL, 0.6))
    words(c, 6.75, 3.72, "nickel")
    c.arrow((6.75, 3.3), (6.75, 2.6), width=1.2)
    pt.molecule(c, (5.45, 1.75), "CO", r=0.24, turn=35)
    for x, t in ((6.45, 70), (7.25, 10), (8.15, 50)):
        pt.molecule(c, (x, 1.7), "H2", r=0.24, turn=t)
    words(c, 6.75, 0.4, "All H atoms leave carbon.")

    panel(c, 9.1, 0.1, 13.35, 6.85, "What the account says")
    c.arrow((9.55, 1.4), (9.55, 5.9), width=1.0)
    words(c, 9.65, 5.85, "enthalpy", pos="right", colour="mutedtext")
    level(c, 9.9, 11.7, 1.95)
    words(c, 10.8, 1.6, "CH₄, H₂O")
    level(c, 9.9, 11.7, 4.9)
    words(c, 10.8, 5.2, "CO, 3 H₂")
    arrow(c, [(12.2, 1.95), (12.2, 4.85)], "energy")
    words(c, 12.02, 3.4, [f"{H_REF:.0f} kJ", "go in"], pos="left", colour=ENERGY)
    words(c, 11.2, 0.85, "2 mol become 4 mol.")
    words(c, 11.2, 0.4, "It costs heat.")

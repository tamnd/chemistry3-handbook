"""A2, Chapter 2, fig:mas-from-gas-to-ion. In the source: many molecules, one beam, one whole ion and one broken molecule."""

from _a2_02 import FULL, GREY, MASS, STRUT, balls, electron, figure, page, plus, tex


@figure("a2-02-from-gas-to-ion", size=(FULL, 3.2), aspect="auto", kind="particles",
        alt="A chamber with a dozen molecules of propane. A thin beam of electrons runs from a hot wire on the left to a plate on "
            "the right. Most molecules are whole and have no sign. One in the beam is whole and has a plus. Another one has broken: "
            "a piece with two carbon atoms has a plus, and a piece with one carbon atom has no sign.")
def source(c):
    page(c, FULL, 3.2)
    c.rounded_rect(1.0, 0.95, 12.5, 7.95, 0.25, color="#64748B", width=2.2, fill="#FAFAF9")
    c.polygon([(1.06, 4.05), (12.2, 4.05), (12.2, 4.95), (1.06, 4.95)], color=None, fill="#E2E8F0")
    c.path([(0.35, 3.8)] + [(0.35 + (0.22 if j % 2 else -0.05), 3.95 + 0.14 * j) for j in range(9)] + [(0.35, 5.22)], color="#C2410C", width=1.6)
    c.text((0.52, 5.62), STRUT + "wire", color="mutedtext")
    c.rounded_rect(12.2, 3.85, 12.42, 5.15, 0.04, color="ink", width=0.8, fill="#CBD5E1")
    for x, y in ((1.35, 4.42), (4.55, 4.3), (5.35, 4.72), (8.95, 4.72), (10.35, 4.36), (11.35, 4.64)):
        electron(c, x, y, 0.12)
        c.arrow((x + 0.16, y), (x + 0.58, y), color="ink", width=0.9)
    for x, y, a, b, s in ((1.9, 6.95, 10, 30, 0), (3.95, 6.2, 70, 20, 40), (6.1, 7.05, 0, 60, -20), (8.35, 6.35, 40, 10, 75),
                          (10.2, 7.05, 20, 40, 15), (11.4, 5.95, 80, 15, -50), (2.0, 2.1, 30, 25, 60), (4.9, 2.0, 15, 50, -10),
                          (9.6, 1.95, 50, 30, 30), (11.35, 2.75, 5, 20, -70)):
        balls(c, "propane", x, y, 0.34, turn=a, tilt=b, spin=s)
    balls(c, "propane", 3.3, 4.5, 0.36, turn=20, tilt=25)
    plus(c, 2.72, 5.12, 0.2, colour=MASS)
    c.text((3.3, 3.45), STRUT + "whole, with a charge", color=MASS)
    balls(c, "propane", 6.6, 4.42, 0.36, turn=20, tilt=25, only=(0, 1))
    plus(c, 6.25, 5.12, 0.2, colour=MASS)
    balls(c, "propane", 7.95, 4.2, 0.36, turn=20, tilt=25, only=(2,), spin=-25)
    c.path([(7.28, 5.0), (7.42, 4.72), (7.2, 4.4), (7.38, 4.05)], color=GREY, width=1.0)
    c.text((7.2, 3.36), STRUT + "broken: " + tex("C2H5", "+") + " and " + tex("CH3"), color=MASS)
    c.text((6.75, 0.45), STRUT + "most molecules are not hit, and pumps take them away", color="mutedtext")

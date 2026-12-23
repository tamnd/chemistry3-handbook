"""A2, Chapter 2, fig:mas-look-here. An electron comes, two leave, and the molecule has a charge: now it can be pushed."""

from _a2_02 import FULL, GREY, MASS, STRUT, balls, electron, figure, page, plus


@figure("a2-02-look-here-first", size=(FULL, 2.35), aspect="auto", kind="particles",
        alt="Three pictures from the left to the right. First a fast electron flies towards a molecule of propane. Then two "
            "electrons fly away and the molecule has a plus sign. In the last picture the molecule with the plus stands between two "
            "metal plates, one positive and one negative, and an arrow shows that it is pushed towards the negative plate.")
def look_here(c):
    page(c, FULL, 2.35)
    for k, words in enumerate(("one electron comes", "two electrons leave", "a push can grip it")):
        x0 = 0.05 + 4.52 * k
        c.rounded_rect(x0, 0.75, x0 + 4.32, 5.92, 0.15, color=GREY, width=0.7, fill="#FAFAF9")
        c.text((x0 + 2.16, 0.38), STRUT + words)
        balls(c, "propane", x0 + 2.4 - 0.25 * (k == 2), 3.3, 0.5, turn=20, tilt=25)
    c.arrow((0.75, 5.0), (1.72, 4.1), color="ink", width=1.4)
    electron(c, 0.6, 5.14, 0.17)
    c.text((1.25, 5.3), STRUT + "fast", color="mutedtext")
    for p, q in (((7.55, 4.25), (8.1, 5.1)), ((7.7, 2.35), (8.2, 1.55))):
        c.arrow(p, q, color="ink", width=1.4)
        electron(c, q[0] + 0.09, q[1] + (0.24 if q[1] > 3 else -0.22), 0.17)
    plus(c, 5.8, 4.35, 0.24, colour=MASS)
    c.rounded_rect(9.35, 1.35, 9.6, 5.3, 0.05, color="ink", width=0.8, fill="#CBD5E1")
    c.rounded_rect(12.92, 1.35, 13.17, 5.3, 0.05, color="ink", width=0.8, fill="#CBD5E1")
    c.text((9.95, 5.4), STRUT + "$+$")
    c.text((12.62, 5.4), STRUT + "$-$")
    plus(c, 10.45, 4.35, 0.24, colour=MASS)
    c.arrow((10.5, 1.95), (12.3, 1.95), color=MASS, width=2.0)

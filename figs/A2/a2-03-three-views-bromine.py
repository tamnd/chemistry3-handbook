"""A2, Chapter 3, fig:twp-three-views. The twin peaks as a spectrum, as a crowd and as two shares."""

from _a2_03 import FULL, GREY, MASS, STRUT, balls, figure, halogen, mass, page, record, tint


@figure("a2-03-three-views-bromine", size=(FULL, 2.75), aspect="auto", kind="three-views",
        alt="Three views. (a) The measured bars of bromomethane at 94 with 100, at 96 with 97 and a small one at 95. (b) A "
            "crowd of twenty molecules, ten of them with a dark ring around the bromine atom. (c) The shares 50.69 and 49.31 "
            "percent as two bars, with 100 and 97.3 below them.")
def three_views_bromine(c):
    page(c, FULL, 2.75)
    for k, words in enumerate(("(a) the spectrum", "(b) the crowd", "(c) the shares")):
        x = 0.05 + 4.52 * k
        c.rounded_rect(x, 0.75, x + 4.32, 6.9, 0.15, color=GREY, width=0.7, fill="white")
        c.text((x + 2.16, 0.38), STRUT + words)
    s = mass(c, (0.45, 4.0, 2.0, 6.0), record("CH3BR", 1, 93.5, 97), 92.6, 97.4, (94, 96), width=6, mark=False)
    s.name(94, 1.0, "100")
    s.name(96, 0.97, "97")
    for k in range(20):
        balls(c, "bromomethane", 5.17 + 1.06 * (k % 4), 1.4 + 1.2 * (k // 4), 0.19, turn=20, tilt=20, heavy=k in (1, 2, 4, 7, 9, 11, 12, 14, 17, 18), spin=70 * k)
    for x, share, h, words, heavy in ((10.3, "50.69 \\%", 100, "100", False), (12.2, "49.31 \\%", 97.3, "97.3", True)):
        c.polygon([(x - 0.45, 2.3), (x + 0.45, 2.3), (x + 0.45, 2.3 + 0.033 * h), (x - 0.45, 2.3 + 0.033 * h)], color="ink", width=0.8, fill=tint(MASS, 0.75))
        c.text((x, 2.3 + 0.033 * h + 0.28), STRUT + share)
        halogen(c, x, 3.4, 0.33, "Br", heavy)
        c.text((x, 1.95), STRUT + ("$^{81}$Br" if heavy else "$^{79}$Br"))
        c.text((x, 1.35), STRUT + r"\textbf{" + words + "}")
    c.segment((9.4, 2.3), (13.1, 2.3), color="ink", width=0.8)

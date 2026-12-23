"""A2, Chapter 2, fig:mas-crowd. Twelve ions on their way and an empty axis, for a problem."""

from _a2_02 import FULL, GREY, MASS, STRUT, balls, figure, page, plus


@figure("a2-02-problem-crowd-to-bars", size=(FULL, 3.4), aspect="auto", kind="particles",
        alt="A tube with twelve ions, each with a plus. Eight are carbon dioxide, with one grey ball between two red ones. Four are "
            "propane, with three grey balls and white ones around. Below is an empty axis from 43.98 to 44.07.")
def crowd(c):
    page(c, FULL, 3.4)
    c.rounded_rect(0.1, 2.75, 13.36, 8.5, 0.25, color="#64748B", width=1.8, fill="#FAFAF9")
    dioxide = ((1.3, 7.5, 10), (4.6, 7.4, -30), (9.7, 7.6, 35), (3.0, 5.2, 70), (6.9, 5.6, 0), (10.6, 5.1, -20), (5.0, 3.7, 20), (12.2, 3.8, 50))
    for x, y, s in dioxide:
        balls(c, "carbon-dioxide", x, y, 0.38, spin=s)
        plus(c, x - 0.45, y + (0.62 if s >= 0 else 0.85), 0.17, colour=MASS)
    for x, y, a, b, s in ((7.3, 7.35, 20, 25, 0), (12.1, 6.7, 60, 20, 40), (1.5, 3.8, 10, 40, -15), (8.6, 3.85, 40, 20, 20)):
        balls(c, "propane", x, y, 0.36, turn=a, tilt=b, spin=s)
        plus(c, x - 0.85, y + 0.68, 0.17, colour=MASS)
    x = lambda v: 0.8 + (v - 43.98) / 0.09 * 11.9
    c.segment((0.8, 1.3), (12.7, 1.3), color="ink", width=0.9)
    for j in range(10):
        v = 43.98 + 0.01 * j
        c.tick((x(v), 1.3), (0, 1), length=5)
        if j % 2 == 0:
            c.text((x(v), 0.92), STRUT + f"{v:.2f}", color="mutedtext")
    c.text((6.73, 0.3), STRUT + "mass of the ion in u")

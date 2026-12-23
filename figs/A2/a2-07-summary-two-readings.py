"""A2, Chapter 7, fig:shi-summary. One signal read twice: its place and its area."""

from _a2_07 import ALIEN, CLOUD, FULL, GREY, PROTON, STRUT, Sheet, figure, np, page, tint


@figure("a2-07-summary-two-readings", size=(FULL, 2.75), aspect="auto", kind="spectrum",
        alt="In the middle a sheet with one filled signal at 3.7 ppm. A line leads from its place on the axis to a box on the left: place, who is "
            "next to me. A line leads from its area to a box on the right: area, how many are we.")
def summary(c):
    page(c, FULL, 2.75)
    s = Sheet(c, (4.45, 9.0, 1.4, 6.0), 6, 0, "proton", (6, 4, 2, 0), "shift in ppm", mark=False)
    u = np.linspace(-1.1, 1.1, 121)
    pts = [(s.x(3.7 + a), s.y(0.72 * 0.03 / (a * a + 0.03))) for a in u]
    c.polygon([(pts[0][0], 1.4), *pts, (pts[-1][0], 1.4)], color=None, fill=tint(PROTON, 0.7))
    c.path(pts, color=PROTON, width=1.6)
    for x0, ink, head, lines in ((0.05, ALIEN, "place", ("What is around me?", "pull of the neighbour", "current of a ring", "solvent")),
                                 (9.4, CLOUD, "area", ("How many are we?", "ratio of the protons", "if they had time to rest", "shares of a mixture"))):
        c.rounded_rect(x0, 1.3, x0 + 4.0, 6.0, 0.15, color=ink, width=1.3, fill="white")
        c.text((x0 + 2.0, 5.5), STRUT + head, color=ink, size="large")
        c.text((x0 + 2.0, 4.6), STRUT + lines[0])
        c.segment((x0 + 0.4, 4.1), (x0 + 3.6, 4.1), color=GREY, width=0.5)
        for k, words in enumerate(lines[1:]):
            c.text((x0 + 2.0, 3.5 - 0.75 * k), STRUT + words, color="mutedtext")
    c.arrow((4.1, 1.75), (s.x(3.7) - 0.05, 1.45), color=ALIEN, width=1.6)
    c.arrow((9.35, 3.1), (s.x(3.7) + 0.12, 2.6), color=CLOUD, width=1.6)

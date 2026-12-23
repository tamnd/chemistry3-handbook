"""Q1, Chapter 6, fig:spi-plane-of-two-electrons. One point of the square stands for two electrons in the box."""

from _q1_06 import INK, KINETIC, PLUS, WALL, electron, page, plane, text, turned

from chb.figlib import figure

W, H = 5.05, 2.9


@figure("q1-06-plane-of-two-electrons", size=(W, H), kind="graph",
        alt="Left two boxes. In the upper one electron 1 is at 0.2 and electron 2 at 0.7 of the length. In the lower one they are exchanged. Right a square with the place of electron 1 to the right and "
            "of electron 2 upward. The point P lies at 0.2 and 0.7, the point Q at 0.7 and 0.2, on the other side of the diagonal.")
def points(c):
    page(c, W, H)
    x0, long = 0.9, 4.0
    for y, name, one, two in ((5.0, "P", 0.2, 0.7), (2.4, "Q", 0.7, 0.2)):
        for x in (x0, x0 + long):
            c.segment((x, y), (x, y + 1.1), color=WALL, width=2.0)
        c.segment((x0, y), (x0 + long, y), color=INK, width=0.8)
        text(c, x0 - 0.45, y + 0.5, name, INK, size="normalsize")
        for n, u, col in (("1", one, PLUS), ("2", two, KINETIC)):
            electron(c, x0 + long * u, y + 0.35, 0.16, col)
            text(c, x0 + long * u, y + 0.55, f"electron {n}", col, "above", gap=2)
            c.tick((x0 + long * u, y), (0, 1))
            c.label((x0 + long * u, y), f"{u:g}L", pos="below", size="footnotesize", gap=3)
    x, y, s = 7.45, 1.35, 5.0
    at = plane(c, x, y, s, None, words=False)
    text(c, x + s / 2, y - 0.42, "place of electron 1", PLUS, "below", gap=3)
    turned(c, x - 0.75, y + 0.45 * s, "place of electron 2")
    for n, p in (("P", (0.2, 0.7)), ("Q", (0.7, 0.2))):
        c.segment(at((p[0], 0)), at(p), color=PLUS, width=0.8, dash="dashed")
        c.segment(at((0, p[1])), at(p), color=KINETIC, width=0.8, dash="dashed")
        c.point(at(p), color=INK, r=2.6)
        text(c, *at(p), n, INK, "above right", gap=2, size="normalsize")
        c.label(at((p[0], 0)), f"{p[0]:g}L", pos="below", size="footnotesize", gap=3)
        c.label(at((0, p[1])), f"{p[1]:g}L", pos="left", size="footnotesize", gap=3)
    c.segment(at((0.2, 0.7)), at((0.7, 0.2)), color=INK, width=0.6, dash="dotted")
    turned(c, x + 0.8 * s, y + 0.8 * s, "same place", 45)

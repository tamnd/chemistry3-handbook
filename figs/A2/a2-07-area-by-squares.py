"""A2, Chapter 7, fig:shi-area-by-squares. Three signals of equal area on squared paper, invented."""

from _a2_07 import FULL, PROTON, STRUT, figure, page, paper, triangle


@figure("a2-07-area-by-squares", size=(FULL, 2.3), aspect="auto", kind="spectrum",
        alt="Squared paper with three signals. The first is a narrow tall triangle, the second a low wide triangle, and the third a group of "
            "four slim triangles beside each other. Under each stands 24 squares.")
def squares(c):
    page(c, FULL, 2.3)
    y0 = 0.75
    paper(c, 0.23, 13.23, y0, 5.75)
    c.segment((0.23, y0), (13.23, y0), color="ink", width=0.9)
    assert triangle(c, 2.48, y0, 3, 16) == 24
    assert triangle(c, 6.73, y0, 12, 4) == 24
    comb = [(1, 6), (3, 6), (3, 6), (1, 6)]                                # share of the comb, base 2 squares each
    total = 0
    for k, (share, _) in enumerate(comb):
        h = 3 * share
        total += triangle(c, 10.35 + 0.5 * k, y0, 2, h)
    assert total == 24
    for x in (2.48, 6.73, 11.1):
        c.text((x, 0.32), STRUT + "24 squares", color=PROTON)

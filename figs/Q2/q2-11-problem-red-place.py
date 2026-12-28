"""Q2, Chapter 11, fig:chg-problem-scales. Two invented molecules of two point charges each, with a scale of its own for each."""

from _q2_11 import FULL, MARK, SMALL, colour_bar, map_of_points, np, page, points_potential, words

from chb.figlib import figure


@figure("q2-11-problem-red-place", size=(FULL, 2.5), kind="graph",
        alt="Two maps. Left a molecule of two atoms with strong red round one end and strong blue round the other, scale from minus 60 to 60. Right a molecule of the same shape with "
            "half of the full red at the edge of one end and half of the full blue at the other, scale from minus 400 to 400.")
def fig(c):
    page(c, FULL, 2.5)
    places = [(-0.65, 0), (0.65, 0)]
    for x, q, top in ((3.4, 0.15, 60), (10.1, 0.45, 400)):
        edge = float(points_potential((-q, q), places, np.array([-2.15, 0.0])))
        assert round(edge, 1) == {0.15: -64.5, 0.45: -193.5}[q]
        map_of_points(c, (-q, q), places, (1.5, 1.5), (x, 3.85), 0.66, top, (-4.3, 4.3, -3, 3))
        for s, p in zip("XY", places):
            words(c, x + 0.66 * p[0], 3.85, s, layer=MARK)
        colour_bar(c, x - 2.2, 1.0, 4.4, top, ticks=(-top, -top / 2, 0, top / 2, top))
    words(c, 6.75, 0.25, "kJ/mol for one $e$", size=SMALL)

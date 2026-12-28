"""Q2, Chapter 11, fig:chg-scale. The potential of three point charges for water, by the formula, with three colour scales."""

from _q2_11 import FULL, MARK, SMALL, colour_bar, cos, map_of_points, np, page, points_potential, radians, sin, words

from chb.figlib import figure

TOPS = (600, 150, 40)


@figure("q2-11-one-potential-three-scales", size=(FULL, 2.4), kind="three-views",
        alt="Three times the same map round water. Left nearly white, in the middle light red above oxygen and light blue on the hydrogen side, right strong red and strong blue. The scales under "
            "them end at 600, 150 and 40 kilojoule per mole.")
def fig(c):
    page(c, FULL, 2.4)
    a, q = radians(52.24), 0.329
    places = [(0, 0), (0.9578 * sin(a), -0.9578 * cos(a)), (-0.9578 * sin(a), -0.9578 * cos(a))]
    charge = (-2 * q, q, q)
    at_ = lambda y: float(points_potential(charge, places, np.array([0.0, y])))  # noqa: E731
    assert [round(at_(y), 1) for y in (3, -3, 4)] == [-55.6, 56.6, -31.9]
    for x, top in zip((2.2, 6.75, 11.3), TOPS):
        o = (x, 3.75)
        map_of_points(c, charge, places, (1.52, 1.2, 1.2), o, 0.5, top, (-4, 4, -4.3, 3.7))
        for s, p in zip("OHH", places):
            words(c, o[0] + 0.5 * p[0], o[1] + 0.5 * p[1], s, size=SMALL, layer=MARK)
        colour_bar(c, x - 1.6, 0.95, 3.2, top)
    words(c, 6.75, 0.2, "kJ/mol for one $e$", size=SMALL)

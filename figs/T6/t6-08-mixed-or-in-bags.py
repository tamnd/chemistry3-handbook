"""T6, Chapter 8, Section 5. Second order in a mixed tank, in a tank with closed bags, and in a tube."""

from _t6 import TANK, TUBE, curve, mark, page, plot, says, words
from _t6_08 import BAG, FULL, figure, tank_bags, tank_mixed

H = 3.0


@figure("t6-08-mixed-or-in-bags", size=(FULL, H), kind="graph",
        alt="Conversion of a second-order reaction against k c0 tau from zero to ten. Three curves rise from zero. The lowest is the mixed tank with 0.500 at two and 0.730 at ten. Above it the tank with closed bags with 0.539 and 0.799. The highest is the tube with 0.667 and 0.909.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.85, 10.4, 6.0), (0, 10), (0, 1), (0, 2, 4, 6, 8, 10), (0, 0.25, 0.5, 0.75, 1), "$kc_0\\tau$", "$X$")
    tube = lambda d: d / (1 + d)  # noqa: E731
    mixed = lambda d: tank_mixed(d, 2) if d > 1e-6 else 0.0  # noqa: E731
    closed = lambda d: tank_bags(d, 2) if d > 1e-6 else 0.0  # noqa: E731
    for f, colour, name, high in ((tube, TUBE, "tube", "0.909"), (closed, BAG, "closed bags", "0.799"), (mixed, TANK, "mixed tank", "0.730")):
        curve(c, at, f, 0, 10, colour, width=2.0, n=80)
        for d in (2, 10):
            mark(c, *at(d, f(d)), colour=colour)
        words(c, at(10, 0)[0] + 0.2, at(0, f(10))[1] + {"tube": 0, "closed bags": 0.02, "mixed tank": -0.12}[name], f"{high} {name}", pos="right", colour=colour)
    words(c, 5.0, 3.1, "at $kc_0\\tau = 2$:", pos="right", colour="mutedtext")
    for k, (v, colour) in enumerate((("0.667", TUBE), ("0.539", BAG), ("0.500", TANK))):
        words(c, 7.2 + 1.1 * k, 3.1, v, pos="right", colour=colour)
    says(c, 13.3, 0.35, "computed for second order; bags and mixed tank have one curve")

"""T6, Chapter 7, section 3. Four curves with four forms, and each one balances at the space time."""

from _t6 import GREY, REAL, TANK, TUBE, WRONG, curve, page, plot, says, under, words
from _t6_07 import FULL, figure, layer_e, same, simpson, tanks_e

H = 2.35
same(simpson(lambda x: x * tanks_e(3, x), 0, 12), 1, 3)
same(simpson(lambda x: 0 if x == 0 else 0.5 / x ** 2, 0.5, 400, 400000), 1, 2)


@figure("t6-07-same-mean", size=(FULL, H), kind="graph",
        alt="Four small graphs over one time axis in units of the space time. One tank falls from the start. Three tanks in a row make a hill. A tube makes one needle at one. A layered flow begins at one half with a sharp edge and has a long tail. Under each curve a small triangle stands at one: all four balance at the space time.")
def way(c):
    page(c, FULL, H)
    for k, (name, colour, f, a) in enumerate((("one tank", TANK, lambda x: tanks_e(1, x), 0), ("three tanks", REAL, lambda x: tanks_e(3, x), 0), ("a tube", TUBE, None, 0), ("in layers", GREY, layer_e, 0.5))):
        x0 = 0.35 + 3.36 * k
        at = plot(c, (x0, 1.7, x0 + 2.65, 4.7), (0, 3.2), (0, 4.2 if k == 3 else 1.35), (), ())
        if f:
            under(c, at, f, a, 3.1, colour)
            if a:
                c.segment(at(a, 0), at(a, f(a)), color=colour, width=2.0)
            curve(c, at, f, a, 3.1, colour=colour, width=2.0)
        else:
            c.segment(at(1, 0), at(1, 1.25), color=colour, width=3.2)
        words(c, x0 + 1.4, 5.5, name, colour=colour if k != 3 else "ink")
        px, py = at(1, 0)
        c.polygon([(px, py - 0.06), (px - 0.2, py - 0.42), (px + 0.2, py - 0.42)], fill=WRONG, color=WRONG, width=0.6)
        words(c, px, py - 0.72, r"$\tau$")
    says(c, 13.3, 0.3, "computed, each with a height of its own")

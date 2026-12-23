"""Q1, Chapter 11, fig:pic-check-which. Three functions on the plane of two electrons, without names."""

from _q1_11 import NARROW, figure, one, page, pair, plane, text

H = 2.1
A, B = pair(4.0, 1, 1), pair(4.0, 1, 0)


def named(x, y):
    """Electron 1 at A and electron 2 at B."""
    return one(x, -2) * one(y, 2)


@figure("q1-11-check-which-picture", size=(NARROW, H), kind="graph",
        alt="Three square planes, a, b and c, with electron 1 to the right and electron 2 upwards. a has four equal hills at the four corners. b has two hills, at the upper left and at the lower right. c has only one hill, at the upper left.")
def three(c):
    page(c, NARROW, H)
    for x, name, f in ((2.3, "a", A), (6.55, "b", B), (10.8, "c", named)):
        top = f(-2, 2)
        plane(c, (x, 3.2), 0.37, f, [top * v for v in (0.06, 0.14, 0.3, 0.6)], n=90, width=0.8)
        text(c, x, 0.45, f"({name})", size="small")

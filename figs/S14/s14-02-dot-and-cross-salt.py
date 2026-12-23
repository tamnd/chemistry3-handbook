"""S14, Chapter 2, fig:giv-dot-and-cross-salt. Sodium chloride with dots and crosses, in square brackets."""

from _s14_02 import MARK, MINUS, PLUS, STRUT, cross, on, page, ring

from chb.figlib import figure


def bracket(c, x, y, w, h, charge):
    for s in (-1, 1):
        c.path([(x + s * (w - 0.18), y + h), (x + s * w, y + h), (x + s * w, y - h), (x + s * (w - 0.18), y - h)], color="ink", width=1.4)
    c.label((x + w + 0.28, y + h - 0.05), charge, pos="center")


@figure("s14-02-dot-and-cross-salt", size=(4.75, 1.5), kind="structure",
        alt="Left, Na in square brackets with a plus outside and no electrons. Right, Cl in square brackets with a minus outside. "
            "Eight electrons stand round Cl in four pairs: seven dots and one cross.")
def dot_and_cross_salt(c):
    page(c, 4.75, 1.5)
    y = 2.2
    bracket(c, 2.6, y, 0.75, 0.85, "+")
    c.label((2.6, y), r"\mathrm{Na}", pos="center", size="large")
    x = 7.3
    bracket(c, x, y, 1.3, 1.25, "-")
    c.label((x, y), r"\mathrm{Cl}", pos="center", size="large")
    ring(c, x, y, 0.88)
    for a in (101, 79, 11, -11, -79, -101, 169):
        c.circle(on(x, y, 0.88, a), 0.075, color=MINUS, fill=MINUS, width=0.3)
    cross(c, *on(x, y, 0.88, 191), 0.09, colour=PLUS)
    c.text((2.6, 0.4), STRUT + "sodium ion", color=MARK)
    c.text((x, 0.4), STRUT + "chloride ion", color=MARK)
    c.text((4.75, 1.32), STRUT + "from Na", color=PLUS, size="footnotesize")
    c.arrow((5.35, 1.45), (x - 1.0, y - 0.23), color=PLUS, width=1.0)

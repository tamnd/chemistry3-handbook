"""S14, Chapter 3, fig:brg-check-find-the-distance. The curve of a crystal of the check, with rays of 110 pm."""

from _s14_03 import FLUORIDE, STRUT, bragg, curve, page, ph

from chb.figlib import FULL, figure


@figure("s14-03-check-find-the-distance", size=(FULL, 2.3), kind="graph",
        alt="A curve of the current over the angle with three thin peaks. The scale has a mark for each degree. The first peak stands between 13 and 14 degrees, the second a little over 28, the third between 45 and 46.")
def find_the_distance(c):
    page(c, FULL, 2.3)
    f = ph.Frame(c, (0, 50), (0, 110), box=(0.9, 1.35, 12.7, 5.2))
    f.axes("", "", xticks=range(0, 51, 5), xticklabels=[f"{t}°" for t in range(0, 51, 5)], yticks=(), over=(0.3, 0.2))
    for t in range(51):
        c.segment(f(t, 0), (f(t, 0)[0], f(t, 0)[1] + 0.14), color="ink", width=0.6)
    curve(c, f, [(bragg(FLUORIDE / 2, n), h) for n, h in ((1, 100), (2, 38), (3, 16))], wide=0.2)
    c.text((6.8, 0.35), STRUT + "angle between the beam and the layers")
    c.text((1.15, 5.4), STRUT + "current in the chamber", pos="right", gap=0)

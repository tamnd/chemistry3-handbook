"""F7, Chapter 11, fig:oct-why-z-squared. Two leaves add up to the shape with the ring."""

from _f7_11 import axes, d_cloud, page, paint

from chb.figlib import FULL, figure


@figure("f7-11-why-z-squared-is-two", size=(FULL, 2.15), kind="orbital",
        alt="A sum of clouds. The clover leaf z squared minus x squared, with plus lobes on z and minus lobes on x, and the clover leaf z squared minus y squared, with plus lobes on z and minus lobes on y, make the shape 2 z squared minus x squared minus y squared, with two long plus lobes on z and a minus ring.")
def both(c):
    page(c, FULL, 2.15)
    for k, (n, words) in enumerate((("z2-x2", "z^2-x^2"), ("z2-y2", "z^2-y^2"), ("z2", "2z^2-x^2-y^2"))):
        v = (32, 20, 1.18, (2.2 + 4.5 * k, 3.0))
        paint(axes(c, v, 1.25) + d_cloud(c, v, n, 1.1 if k < 2 else 1.22, size=""))
        c.label((v[3][0], 0.5), words, pos="center")
    c.label((4.45, 3.0), "+", pos="center", size="large")
    c.label((8.95, 3.0), "=", pos="center", size="large")

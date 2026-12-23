"""P3, Chapter 5, fig:low-check-area. Three curves of one crystal, each with its area from 100 to 200 K."""

from _p3_05 import GREY, C, curve, draw, page, physics, ratio, tint, under, words

from chb.figlib import FULL, figure


@figure("p3-05-check-which-area", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="Three graphs against temperature, each with the area from 100 to 200 K marked. Upwards stand the heat capacity, which climbs, the heat capacity over T, which has a "
            "peak near 44 K, and the heat capacity over T squared, which has its peak in the cold and falls fast.")
def three(c):
    page(c, FULL, 2.2)
    fs = ((r"$C_p$", C), (r"$C_p/T$", ratio), (r"$C_p/T^2$", lambda T: ratio(T) / T if T else 0.0))
    for k, (name, g) in enumerate(fs):
        x = 0.4 + 4.45 * k
        pts = curve(g, 0, 300)
        high = max(p[1] for p in pts)
        f = physics.Frame(c, (0, 310), (0, 1.12 * high), box=(x, 0.95, x + 3.7, 4.4))
        under(c, f, [p for p in curve(g, 100, 200)], tint(GREY, 0.6))
        f.axes("", "", "", "", xticks=(100, 200, 300), yticks=(), over=0.15)
        draw(c, f, pts, "ink")
        words(c, x, 5.0, name, pos="right")
    words(c, 6.7, 0.3, "temperature in K", "mutedtext")

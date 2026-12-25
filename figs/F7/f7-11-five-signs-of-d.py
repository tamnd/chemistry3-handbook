"""F7, Chapter 11, fig:oct-five-signs. The five d clouds, large, with their signs and the axes."""

from _f7_11 import NAME, axes, d_cloud, page, paint

from chb.figlib import FULL, figure

LONG = {"xy": "xy", "xz": "xz", "yz": "yz", "x2": "x^2-y^2", "z2": "2z^2-x^2-y^2"}


@figure("f7-11-five-signs-of-d", size=(FULL, 2.2), kind="orbital",
        alt="Five d clouds in a row, each with the axes x, y and z. For xy, xz and yz the four lobes lie between the two axes of the name, plus where the two letters have equal signs. For x squared minus y squared the plus lobes lie on x and the minus lobes on y. For z squared two plus lobes lie on z and a minus ring lies round them.")
def five(c):
    page(c, FULL, 2.2)
    for k, n in enumerate(("xy", "xz", "yz", "x2", "z2")):
        at = (1.4 + 2.62 * k + (0.18 if k > 2 else 0), 3.2)
        v = (28, 20, 1.0, at)
        paint(axes(c, v, 1.25, off=0.17) + d_cloud(c, v, n, 1.12))
        c.label((at[0], 1.35), LONG[n], pos="center", size="small")
        if NAME[n] != LONG[n]:
            c.text((at[0] - 0.25, 0.98), "short name", size="footnotesize", color="mutedtext")
            c.label((at[0] + 0.62, 0.98), NAME[n], pos="right", gap=0, size="footnotesize", color="mutedtext")
    for a, b, words in ((0.35, 7.95, "lobes between the axes"), (8.3, 13.15, "lobes on the axes")):
        c.path([(a, 0.7), (a, 0.58), (b, 0.58), (b, 0.7)], color="#94A3B8", width=1.0)
        c.text(((a + b) / 2, 0.27), words, size="small")

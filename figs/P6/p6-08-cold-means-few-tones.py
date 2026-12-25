"""P6, Chapter 8, fig:qui-ball. The tones that are awake at three temperatures."""

from _p6_08 import FULL, GREY, MANY, SMALL, cos, page, pi, sin, tint, words

from chb.figlib import figure

COLD = ((1, "all of them"), (0.5, "one of 8"), (0.1, "one of 1000"))


@figure("p6-08-cold-means-few-tones", size=(FULL, 2.45), kind="drawing",
        alt="Three eighths of a ball. In the first all of it is filled, in the second an eighth of a ball of half the radius, in the third "
        "one of a tenth of the radius.")
def f(c):
    page(c, FULL, 2.45)
    big = 2.35

    def piece(x, y, r, color, k, width):
        def at(p):
            return x + r * (p[0] - 0.42 * p[1]), y + r * (p[2] - 0.28 * p[1])

        arcs = []
        for u, v in (((1, 0, 0), (0, 0, 1)), ((0, 0, 1), (0, 1, 0)), ((0, 1, 0), (1, 0, 0))):
            arcs.append([at([cos(pi / 2 * i / 30) * a + sin(pi / 2 * i / 30) * b for a, b in zip(u, v)]) for i in range(31)])
        c.path([p for arc in arcs for p in arc], closed=True, color=color, width=width, fill=tint(color, k))
        for d in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
            c.segment((x, y), at(d), color=color, width=0.6)

    for i, (t, share) in enumerate(COLD):
        x, y = 1.75 + 4.35 * i, 2.6
        piece(x, y, big, GREY, 0.93, 0.9)
        piece(x, y, big * t, MANY, 0.45, 1.0)
        words(c, x + 0.7, 5.75, ("$T = \\theta_\\mathrm{D}$", "$T = \\theta_\\mathrm{D}/2$", "$T = \\theta_\\mathrm{D}/10$")[i])
        words(c, x + 0.7, 1.0, share, color=MANY)
        assert f"{t**3:g}" == ("1", "0.125", "0.001")[i]
    words(c, 6.75, 0.35, "filled: tones with a step below $kT$", size=SMALL, color=GREY)

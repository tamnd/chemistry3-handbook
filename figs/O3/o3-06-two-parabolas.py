"""O3, Chapter 6: two parabolas."""

from _o3_06 import GREY, IN, OUT, np, page, words

from chb.figlib import FULL, figure


@figure("o3-06-two-parabolas", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Two pictures. Left, along the road: a hill, dashed, and the same hill tilted down to the right, whose top lies further left. Right, across the road: a "
            "valley, dashed, and the same valley tilted down to the right, whose bottom lies further right.")
def two_parabolas(c):
    page(c, FULL, 2.4)
    s = 1.1
    for x0, k, y0, rows in ((3.4, -1, 3.75, ("along the road: a hill", "the top goes left")), (10.2, 1, 2.05, ("across the road: a valley", "the bottom goes right"))):
        u = np.linspace(-1.75, 1.75, 80)
        f = lambda x, tilt: y0 + 0.62 * (k * x * x - tilt * x)
        c.path([(x0 + 1.25 * x, f(x, 0)) for x in u], color=GREY, width=1.0, dash="dashed")
        v = u[(f(u, s) > 1.05) & (f(u, s) < 4.95)]
        c.path([(x0 + 1.25 * x, f(x, s)) for x in v], color=IN if k < 0 else OUT, width=1.6)
        new = k * s / 2
        c.circle((x0, y0), 0.09, fill="white", color=GREY, width=1.0)
        c.circle((x0 + 1.25 * new, f(new, s)), 0.1, fill=IN if k < 0 else OUT, color=IN if k < 0 else OUT)
        c.path([(x0 + 1.25 * new, f(new, s)), (x0 + 1.25 * new, 0.85)], color=IN if k < 0 else OUT, width=0.6, dash="dotted")
        c.segment((x0, y0), (x0, 0.85), color=GREY, width=0.6, dash="dotted")
        c.arrow((x0, 0.85), (x0 + 1.25 * new, 0.85), color=IN if k < 0 else OUT, width=1.2)
        words(c, x0, 5.55, rows[0])
        words(c, x0, 0.4, rows[1], IN if k < 0 else OUT)
    c.arrow((6.1, 3.35), (7.5, 2.75), color="ink", width=1.4)
    words(c, 6.8, 3.6, "tilt")

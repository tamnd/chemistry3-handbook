"""A3, Chapter 8, fig:ppr-same. The hill of the differences for two people with 0.02 each."""

from _a3_08 import FIRST, GREY, UNDER, WRONG, bell, math, np, page, plot, spot, tint, words

from chb.figlib import FULL, figure

H = 3.0
SD = 0.02 * math.sqrt(2)


@figure("a3-08-same-or-not", size=(FULL, H), kind="graph",
        alt="A bell curve of the difference of two values, with its middle at 0 and a standard deviation of 0.028. The part between -0.055 and 0.055 is grey and "
            "holds 95 percent. An arrow marks the difference 0.04 inside it.")
def same(c):
    page(c, FULL, H)
    f = plot(c, (0.9, 1.35, 12.5, 6.2), (-0.12, 0.12), (0, 15), (-0.12, -0.08, -0.04, 0, 0.04, 0.08, 0.12), (), r"difference of the two values of $R_\mathrm{f}$", grid=False)
    edge = 1.96 * SD
    inside = [spot(f, x, bell(x, 0, SD)) for x in np.linspace(-edge, edge, 80)]
    c.polygon([spot(f, -edge, 0), *inside, spot(f, edge, 0)], fill=tint(GREY, 0.68), color=None, layer=UNDER)
    for a, b in ((-0.12, -edge), (edge, 0.12)):
        c.polygon([spot(f, a, 0), *[spot(f, x, bell(x, 0, SD)) for x in np.linspace(a, b, 40)], spot(f, b, 0)], fill=tint(WRONG, 0.6), color=None, layer=UNDER)
    c.path([spot(f, x, bell(x, 0, SD)) for x in np.linspace(-0.12, 0.12, 200)], color="ink", width=1.6)
    words(c, spot(f, 0, 0)[0], spot(f, 0, 5.5)[1], "95 of 100")
    words(c, spot(f, 0, 0)[0], spot(f, 0, 4.2)[1], "pairs")
    for s in (-1, 1):
        p = spot(f, s * edge, 0)
        c.segment(p, (p[0], p[1] + 2.6), color=WRONG, width=1.1, dash="dashed")
        words(c, p[0], p[1] + 2.9, "0.055" if s > 0 else "$-0.055$", WRONG)
        words(c, p[0] + s * 0.3, p[1] + 1.4, "look for a reason", WRONG, "right" if s > 0 else "left")
    p = spot(f, 0.04, 0)
    c.arrow((p[0], p[1] + 4.3), (p[0], p[1] + 0.1), color=FIRST, width=1.4)
    words(c, p[0] + 0.15, p[1] + 4.3, "0.44 and 0.40", FIRST, "right")

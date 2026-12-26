"""T2, Chapter 5, fig:cnv-six-pipes-one-curve. The same 74 points as friction factor against Reynolds number, with two lines."""

from _t2 import GREY, STILL, says, words
from _t2_05 import BACK, INK, SHAPE, logs, mark, page, points, rect

from chb.figlib import FULL, figure


@figure("t2-05-six-pipes-one-curve", size=(FULL, 3.2), kind="graph",
        alt="The same points on new axes. They lie on two lines: a steep one that falls until a Reynolds number of about 2100, and a "
            "flat one that starts near 4000 with a jump upwards.")
def views(c):
    page(c, FULL, 3.2)
    names = {-2: "0.01", -1: "0.1", 0: "1", 1: "10"}
    g = logs(c, (1.7, 1.4, 10.4, 7.2), (0.9, 6), (-2.1, 0.95), "Reynolds number", "friction factor $f$", yword=lambda k: names[k])
    rect(c, g(2100, 1)[0], 1.4, g(4000, 1)[0], 7.2, colour=None, fill=STILL, k=0.8, width=0, layer=BACK)
    c.path([g(9, 64 / 9), g(2100, 64 / 2100)], color="ink", width=1.3)
    c.path([g(4000, 0.316 * 4000**-0.25), g(1e6, 0.316 * 1e6**-0.25)], color="ink", width=1.3)
    c.path([g(4000, 0.316 * 4000**-0.25), g(1500, 0.316 * 1500**-0.25)], color=GREY, width=0.8, dash="dashed")
    for fluid, d, _, _, re, f in points():
        mark(c, g(re, f), SHAPE[d], INK[fluid])
    words(c, *g(170, 1.6), "$f = 64/\\mathrm{Re}$", pos="right")
    words(c, *g(18000, 0.055), "$f = 0.316\\,\\mathrm{Re}^{-1/4}$", pos="right")
    words(c, *g(2900, 5.6), ["now this,", "now that"], colour=STILL)
    words(c, 11.9, 7.0, "width of the pipe")
    for i, (d, shape) in enumerate(SHAPE.items()):
        mark(c, (11.3, 6.5 - 0.45 * i), shape, "ink")
        words(c, 11.55, 6.5 - 0.45 * i, f"{d:.0f} mm" if d > 100 else f"{d:.1f} mm", pos="right")
    for i, (name, ink) in enumerate(INK.items()):
        mark(c, (11.3, 3.35 - 0.45 * i), "circle", ink, r=0.11)
        words(c, 11.55, 3.35 - 0.45 * i, name, pos="right", colour=ink)
    says(c, 13.2, 0.35, "measured")

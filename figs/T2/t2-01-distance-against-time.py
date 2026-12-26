"""T2, Chapter 1, fig:stw-distance-against-time. The typical distance against the time on two axes in powers of ten, for
sugar in water and vapour in air."""

from _t2 import GREY, SUGAR, WATER, says, tint, words
from _t2_01 import BACK, DAY, D_SUGAR, MARK, graph, math, page, reach, ten
from _t2_numbers import D_VAPOUR

from chb.figlib import FULL, figure

MARKS = ((0, "1 s"), (math.log10(3600), "1 h"), (math.log10(DAY), "1 day"), (math.log10(3.156e7), "1 year"))


@figure("t2-01-distance-against-time", size=(FULL, 3.1), kind="graph",
        alt="Two straight lines that climb side by side on axes in powers of ten. Sugar in water passes 1 centimetre after about a "
            "day. Water vapour in air is two hundred times further at each time.")
def views(c):
    page(c, FULL, 3.1)
    g = graph(c, (1.6, 1.5, 9.6, 6.7), (-3, 9), (-6, 2), [], [], "time in seconds", "typical distance in metres")
    for k in range(-3, 10, 3):
        c.segment(g(k, -6), g(k, 2), color=tint(GREY, 0.6), width=0.5, layer=BACK)
        words(c, g(k, 0)[0], 1.2, ten(k))
    for k in range(-6, 3, 2):
        c.segment(g(-3, k), g(9, k), color=tint(GREY, 0.6), width=0.5, layer=BACK)
        words(c, 1.5, g(0, k)[1], ten(k), pos="left")
    for d, ink, name, t in ((D_VAPOUR, WATER, ["water vapour", "in air"], 2.2), (D_SUGAR, SUGAR, ["sugar", "in water"], 5.4)):
        end = min(9.0, 4 - math.log10(2 * d))
        c.path([g(-3, math.log10(reach(1e-3, d))), g(end, math.log10(reach(10**end, d)))], color=ink, width=1.9)
    words(c, *g(0.2, -0.6), "vapour in air", colour=WATER)
    words(c, *g(5.9, -3.6), "sugar in water", colour=SUGAR)
    for x, name in MARKS:
        y = math.log10(reach(10**x))
        c.circle(g(x, y), 0.085, fill=SUGAR, color=SUGAR, width=0.5, layer=MARK)
    y = 5.9
    words(c, 10.1, y, "sugar in water:", pos="right", colour=SUGAR)
    for i, (x, name) in enumerate(MARKS):
        d = 1000 * reach(10**x)
        words(c, 10.1, y - 0.55 * (i + 1), f"{name}: {d:.2g} mm" if d < 100 else f"{name}: {d / 10:.0f} cm", pos="right")
    says(c, 13.2, 0.3, "computed")

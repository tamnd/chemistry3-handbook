"""A3, Chapter 8, fig:ppr-silica. A wall of silica with OH groups, a guest that sits and one that passes."""

from _a3_08 import FIRST, SECOND, WATER, math, model, page, tint, words

from chb.figlib import FULL, figure

H = 3.1


@figure("a3-08-silica-from-near", size=(FULL, H), kind="drawing",
        alt="Below, a wall of silica grains with OH groups standing on it. A flat blue guest lies on the wall with three dashed bonds to the OH groups. An ochre "
            "guest with one polar group swims above with an arrow to the right. A scale of 1 nanometre is at the side.")
def silica(c):
    page(c, FULL, H)
    unit = 2.6                                               # centimetres for a nanometre
    grey = "#6B7280"
    c.polygon([(0.3, 0.3), (13.1, 0.3), (13.1, 2.0), *[(13.1 - 0.32 * k, 2.0 + 0.09 * math.sin(1.1 * k)) for k in range(1, 40)], (0.3, 2.0)], fill=tint(grey, 0.72), color=grey, width=1.0)
    words(c, 6.7, 1.05, "silica")
    gap = unit / math.sqrt(5)
    n = int(12.2 // gap)
    ohs = [0.9 + gap * k for k in range(n + 1)]
    for x in ohs:
        c.segment((x, 2.05), (x, 2.5), color="ink", width=1.2)
        words(c, x, 2.75, "OH")
    c.rounded_rect(ohs[2] - 0.1, 3.65, ohs[4] + 0.1, 4.2, 0.2, color=FIRST, width=1.3, fill=tint(FIRST, 0.6))
    for x in ohs[2:5]:
        c.segment((x, 3.0), (x, 3.65), color=FIRST, width=1.3, dash="densely dashed")
    words(c, ohs[3], 4.6, "a guest with polar groups sits", FIRST)
    x = 9.4
    c.rounded_rect(x - 1.0, 5.6, x + 1.0, 6.15, 0.2, color=SECOND, width=1.4, fill=tint(SECOND, 0.75))
    c.arrow((x + 1.05, 5.87), (x + 2.7, 5.87), color=WATER, width=1.6)
    words(c, x, 6.55, "a less polar one goes with the liquid", SECOND)
    c.arrow((0.9, 5.87), (3.4, 5.87), color=WATER, width=1.6)
    words(c, 0.9, 6.3, "the liquid", WATER, "right")
    c.segment((10.1, 4.35), (10.1 + unit, 4.35), color="ink", width=1.3)
    for e in (10.1, 10.1 + unit):
        c.segment((e, 4.25), (e, 4.45), color="ink", width=1.3)
    words(c, 10.1 + unit / 2, 4.0, "1 nm")
    model(c, 13.3, 7.45)

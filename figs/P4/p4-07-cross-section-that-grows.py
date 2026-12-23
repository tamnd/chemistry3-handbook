"""P4, Chapter 7, fig:hit-growing. The good part of the disc against the energy of the meeting."""

from _p4_07 import INK, READY, SHAPE, WIDE, frame, label, math, page, tint

from chb.figlib import figure

H = 2.6


@figure("p4-07-cross-section-that-grows", size=(WIDE, H), kind="graph",
        alt="The good part of the disc against the energy in units of the threshold. It is zero up to 1, then it rises steeply, is one half at 2, and comes "
            "slowly near 1. Four small discs above the curve show the good spot at 1, 2, 3 and 5 thresholds.")
def cross_section_that_grows(c):
    page(c, WIDE, H)
    f = frame(c, (0, 6), (0, 1), (1.45, 1.0, 10.0, 4.75))
    f.axes(r"\varepsilon/\varepsilon_0", r"\mathrm{good\ part\ of\ the\ disc}", "", "", xticks=(0, 1, 2, 3, 4, 5), yticks=(0, 0.5, 1), over=0.25)
    f.curve(([0, 1], [0, 0]), color=READY, width=2.0)
    f.curve(lambda y: 1 - 1 / y, 1, 6, color=READY, width=2.0)
    for y in (1, 2, 3, 5):
        g = 1 - 1 / y
        x, h = f(y, 0)[0], 5.75
        c.circle((x, h), 0.5, n=48, color=INK, width=0.8, fill=tint(INK, 0.9))
        if g:
            c.circle((x, h), 0.5 * math.sqrt(g), n=48, color=SHAPE, width=0.8, fill=tint(SHAPE, 0.5))
        c.point(f(y, g), color=READY, r=2.2)
    label(c, *f(2.1, 0.44), "half of the disc", READY)
    label(c, *f(0.08, 0.12), "nothing", READY)

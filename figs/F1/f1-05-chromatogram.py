"""F1, Chapter 5, fig:are-chromatogram. A column pulls two substances apart, and a detector at its end draws two peaks."""

from _f1_05 import A_PEAK, AREA, B_PEAK, CURVE, THIRD, peak

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

AT = (40.0, 75.0)                                      # s, when the two substances leave the column


@figure("f1-05-chromatogram", size=(FULL, 3.2), kind="apparatus",
        alt="Above, a long tube. Gas comes in at the left. In the tube are two groups of dots, green ones in front and violet ones "
            "behind them, spread out more. At the right end stands a detector. Below, the signal of the detector in millivolts "
            "against the time: a high narrow peak A at 40 seconds and a peak B at 75 seconds, half as high and wider.")
def chromatogram(c):
    y0, y1 = 7.3, 8.3
    c.rounded_rect(1.7, y0, 12.4, y1, r=0.15, color="ink", width=1.0)
    c.arrow((0.1, 7.8), (1.6, 7.8), color="ink", width=1.0)
    c.text((0.0, 8.3), "gas", pos="right", gap=0)
    # two groups of dots; the places are fixed by hand
    for x, y in ((9.7, .3), (9.9, .7), (10.1, .5), (10.2, .2), (10.3, .8), (10.45, .45), (10.55, .7), (10.7, .3), (10.9, .55), (10.0, .15)):
        c.circle((x, y0 + y), 0.075, color=AREA, fill=AREA, width=0.4)
    for x, y in ((3.6, .5), (4.1, .25), (4.4, .75), (4.8, .45), (5.0, .8), (5.3, .2), (5.5, .6), (5.9, .35), (6.2, .75), (6.7, .5),
                 (5.15, .5), (4.6, .15)):
        c.circle((x, y0 + y), 0.075, color=THIRD, fill=THIRD, width=0.4)
    c.text((10.3, y1), "A", pos="above", color=AREA, gap=3)
    c.text((5.15, y1), "B", pos="above", color=THIRD, gap=3)
    c.rounded_rect(12.4, 6.95, 15.4, 8.65, r=0.2, fill=tint(CURVE, 0.7), color="ink", width=1.0)
    c.text((13.9, 7.8), "detector", pos="center")
    c.text((1.8, 6.8), "column", pos="right", gap=0)
    f = ph.Frame(c, (0, 100), (0, 115), box=(1.0, 0, 15.4, 4.9))
    f.axes("", "", "", "", xticks=(0, 20, 40, 60, 80, 100), yticks=(0, 50, 100), over=0.3)
    for (h, s), at, hue in zip((A_PEAK, B_PEAK), AT, (AREA, THIRD), strict=True):
        ts = [at + s * (-4 + 0.1 * i) for i in range(81)]
        c.polygon([f(ts[0], 0), *(f(t, peak(t, h, s, at)) for t in ts), f(ts[-1], 0)], fill=tint(hue, 0.65), color="none", width=0)
    c.curve([f(0.5 * i, sum(peak(0.5 * i, h, s, at) for (h, s), at in zip((A_PEAK, B_PEAK), AT, strict=True))) for i in range(201)],
            color=CURVE, width=1.6)
    c.text(f(44, 90), "A", pos="right", color=AREA, gap=2)
    c.text(f(82, 42), "B", pos="right", color=THIRD, gap=2)
    c.text((1.1, 5.5), "signal (mV)", pos="right", gap=0)
    c.text((15.4, -1.25), "time (s)", pos="left", gap=0)

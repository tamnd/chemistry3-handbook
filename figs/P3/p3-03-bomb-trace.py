"""P3, Chapter 3, fig:tab-trace. The readings of 27 January 1913, in kelvin above the first one."""

from _p3_03 import HEAT, STOCK, WORK, grey, line, page, physics, readings, tint, words

from chb.figlib import FULL, figure

PER_OHM = 10.1035                                    # kelvin for one ohm at this temperature, from the paper
ALL = readings("data/P3/dickinson-1915/extract/electric.csv")
T0, R0 = ALL[0][1], ALL[0][2]
P = [(w, (t - T0) / 60, (r - R0) * PER_OHM) for w, t, r in ALL]


@figure("p3-03-bomb-trace", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="The temperature against the time for 34 minutes. It climbs slowly for 8 minutes, rises by about 5 kelvin in 5 minutes, and then falls slowly. "
            "Below, the part before climbs by 0.09 kelvin in 8 minutes, and the part after falls by 0.02 kelvin in 18 minutes.")
def trace(c):
    page(c, FULL, 3.6)
    f = physics.Frame(c, (0, 35), (0, 5.5), box=(1.2, 5.0, 13.0, 8.5))
    f.axes("", "", "", "", xticks=(0, 10, 20, 30), yticks=(0, 1, 2, 3, 4, 5))
    on = (2 * 3600 + 55 * 60 + 31 - T0) / 60 - 2.5            # the middle of the heating, 2:55:31, less one half of 300 s
    c.path([tuple(f(on, 0)), tuple(f(on + 5, 0)), tuple(f(on + 5, 5.5)), tuple(f(on, 5.5))], closed=True, fill=tint(WORK, 0.9), color=None)
    for w, t, y in P:
        c.circle(tuple(f(t, y)), 0.055, n=16, fill=HEAT if w == "during" else STOCK, color=None)
    words(c, *f(10.9, 5.0), "heater on", WORK)
    words(c, *f(3.2, 1.0), "before", STOCK)
    words(c, *f(25, 4.5), "after", STOCK)
    grey(c, 0.1, 8.8, "degrees above the first reading, in K", pos="right")
    b = [(t, y) for w, t, y in P if w == "before"]
    a = [(t, y) for w, t, y in P if w == "after"]
    for pts, box, xr, yr, xt, yt in ((b, (1.2, 1.1, 6.0, 3.75), (0, 9), (0, 0.1), (0, 3, 6, 9), (0, 0.05, 0.1)),
                                     (a, (8.2, 1.1, 13.0, 3.75), (14, 35), (5.15, 5.25), (15, 20, 25, 30, 35), (5.15, 5.2, 5.25))):
        g = physics.Frame(c, xr, yr, box=box)
        g.axes("", "", "", "", xticks=xt, yticks=yt)
        use = [p for p in pts if p[0] > 16.5] if pts is a else pts
        s, i = line(use)
        lo, hi = (0, 9) if pts is b else (15, 35)
        c.segment(tuple(g(lo, s * lo + i)), tuple(g(hi, s * hi + i)), color=HEAT, width=1.0)
        for t, y in pts:
            c.circle(tuple(g(t, y)), 0.06, n=16, fill=STOCK, color=None)
        x = (box[0] + box[2]) / 2
        if pts is b:
            assert abs(s - 0.0105) < 2e-4
            words(c, x - 0.5, 3.4, "$+0.0105$ K in a minute", HEAT)
        else:
            assert abs(s + 0.00098) < 8e-5, s
            words(c, x + 0.3, 3.4, "$-0.001$ K in a minute", HEAT)
    grey(c, 0.1, 4.25, "before, made larger", pos="right")
    grey(c, 7.1, 4.25, "after, made larger", pos="right")
    words(c, 6.73, 0.3, "time in minutes")

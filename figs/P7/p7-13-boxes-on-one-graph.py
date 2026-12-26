"""P7, Chapter 13, fig:pwr-boxes-on-one-graph. Power against energy, both for one kilogram."""

import math

from _p7_13 import box, graph, page, say, tint

from chb.figlib import FULL, MARK, figure

BANDS = (("capacitors", 1.5, 3.9, 2000, 10000, "#0F766E"), ("", 4, 9, 3000, 10000, "#0F766E"), ("lead", 35, 40, 170, 190, "#57606B"), ("", 100, 265, 300, 1500, "#7C3AED"))
TIMES = ((1 / 3600, "1 s"), (1 / 60, "1 minute"), (1, "1 hour"))


@figure("p7-13-boxes-on-one-graph", size=(FULL, 3.4), kind="phase-map",
        alt="Power from 10 to 100,000 watts for each kilogram against energy from 1 to 1000 watt-hours for each kilogram, both in steps of ten. Capacitors lie at 1.5 to 9 and 2000 to 10,000. Lead is a small box at 35 to 40 and 180. Lithium-ion lies at 100 to 265 and 300 to 1500, and iron phosphate at 95 to 172 "
            "with a top at 2400. Slanted lines mark one second, one minute and one hour.")
def boxes(c):
    page(c, FULL, 3.4)
    f = graph(c, (0, 3), (1, 5), (2.0, 1.25, 11.6, 7.8), range(4), range(1, 6), "energy, Wh/kg", "power, W/kg", xl=["1", "10", "100", "1000"], yl=["10", "100", "1000", "10,000", "100,000"])
    for t, words in TIMES:
        lo, hi = max(0, 1 + math.log10(t)), min(3, 5 + math.log10(t))
        c.segment(f(lo, lo - math.log10(t)), f(hi, hi - math.log10(t)), color="muted", dash="dashed", width=0.9)
        say(c, f(hi, hi - math.log10(t)) if t > 0.01 else f(hi + 0.02, 4.75), words, gap=4, color="muted")
    for name, e0, e1, p0, p1, colour in BANDS:
        a, b = f(math.log10(e0), math.log10(p0)), f(math.log10(e1), math.log10(p1))
        box(c, *a, *b, colour=colour, fill=tint(colour, 0.6), width=1.1, layer=MARK)
        if name == "capacitors":
            say(c, (b[0] + 0.1, a[1]), "capacitors", pos="below", gap=4, color=colour)
        if name == "lead":
            say(c, a, "lead", pos="left", gap=4, color=colour)
    iron = "#C2410C"
    (x0, y0), (x1, y1) = f(math.log10(95), math.log10(300)), f(math.log10(172), math.log10(2400))
    c.segment((x0, y1), (x1, y1), color=iron, width=1.6, layer=MARK)
    for x in (x0, x1):
        c.segment((x, y0), (x, y1), color=iron, width=1.1, dash="dashed", layer=MARK)
    say(c, (x0 + 0.2, y1 + 0.3), "iron phosphate", gap=0, color=iron)
    say(c, f(math.log10(265), math.log10(1250)), "lithium-ion", pos="right", gap=4, color="#7C3AED")

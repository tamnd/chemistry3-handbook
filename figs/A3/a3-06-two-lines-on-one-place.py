"""A3, Chapter 6, fig:flm-one-place-fig. Zinc and copper in the band of one slit, the still picture of line-chooser."""

from _a3 import ANALYTE, DISTURB, hatch, model, page, tint
from _a3_06 import bell, words
from _a3_numbers import PLASMA

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.8
BAND, WIDE = 35, 10                      # pm: the band (epametals2001), and the width that the instrument gives to each line (invented)
COPPER, STRONG = 213.853, 0.8            # nm (epametals2001), and the invented height beside zinc = 1
OFF = 1000 * (COPPER - PLASMA["Zn"][0])
assert round(OFF) == -3 and 11 < BAND / abs(OFF) < 12


@figure("a3-06-two-lines-on-one-place", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="On the left a graph around the line of zinc. The line of copper lies 3 picometres beside it, and both stand in the band of the slit, 35 picometres wide. Their sum is one single peak. "
            "On the right two bars: at 213.856 nanometres zinc and copper together give 1.8, at 206.200 nanometres zinc gives 1.")
def two(c):
    page(c, FULL, H)
    f = ph.Frame(c, (-25, 25), (0, 2), box=(0.6, 1.15, 7.8, 5.9))
    (x0, y0), (x1, y1) = f(-BAND / 2, 0), f(BAND / 2, 2)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint("#86198F", 0.88), color=None)
    xs = [-25 + 0.25 * k for k in range(201)]
    c.polygon([f(-25, 0), *[f(x, bell(x, 0, WIDE)) for x in xs], f(25, 0)], fill=tint(ANALYTE, 0.75), color=None)
    f.curve(lambda x: bell(x, 0, WIDE), color=ANALYTE, width=1.6)
    f.curve(lambda x: STRONG * bell(x, OFF, WIDE), color=DISTURB, width=1.6, dash="dashed")
    f.curve(lambda x: bell(x, 0, WIDE) + STRONG * bell(x, OFF, WIDE), color="ink", width=2.0)
    f.axes("", "", "", "", xticks=(-20, -10, 0, 10, 20), yticks=(), grid=False, over=(0.2, 0))
    c.arrow((x0, 6.2), (x1, 6.2), color="#86198F", width=1.0, both=True)
    words(c, (x0 + x1) / 2, 6.55, "band of the slit: 35 pm", color="#86198F")
    words(c, 4.2, 0.3, "distance from the line of zinc, pm", color="mutedtext")
    words(c, f(5.5, 0)[0], f(0, 1.62)[1], "sum", pos="right")
    words(c, f(6.6, 0)[0], f(0, 0.62)[1], "zinc", pos="right", color=ANALYTE)
    words(c, f(-10.5, 0)[0], f(0, 0.55)[1], "copper", pos="left", color=DISTURB)
    base, unit = 1.15, 2.1
    for x, name, more in ((9.4, "213.856 nm", STRONG), (12.0, "206.200 nm", 0)):
        c.polygon([(x - 0.5, base), (x + 0.5, base), (x + 0.5, base + unit), (x - 0.5, base + unit)], fill=tint(ANALYTE, 0.55), color=ANALYTE, width=1.0)
        words(c, x, base + unit / 2, "zinc", color="ink")
        if more:
            hatch(c, x - 0.5, base + unit, x + 0.5, base + unit * (1 + more), DISTURB, 0.2)
            words(c, x + 0.62, base + unit * (1 + more / 2), "copper", pos="right", color=DISTURB)
        words(c, x, base + unit * (1 + more) + 0.28, f"{1 + more:g}")
        words(c, x, 0.75, name, color="mutedtext")
    c.segment((8.5, base), (13.1, base), color="ink", width=1.0)
    words(c, 10.7, 6.2, "what each place tells", color="mutedtext")
    model(c, 13.3, 6.75)

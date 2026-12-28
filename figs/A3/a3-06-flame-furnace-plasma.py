"""A3, Chapter 6, fig:flm-hot-places. The hot places of the chapter on one scale in kelvin."""

from _a3 import page, tint
from _a3_06 import GLOW, GREY, STEEL, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.9
# in degrees Celsius: harveyac21atoms, Table of flames and the text on the furnace; in kelvin: harveyac21emission
FLAMES = (("natural gas in air", 1700, 1900), ("acetylene in air", 2100, 2400), ("acetylene, dinitrogen oxide", 2600, 2800))
TUBE, LOOK, FOOT = (2000, 3000), (6000, 8000), 10000
ROWS = [(n, a + 273, b + 273, GLOW) for n, a, b in FLAMES] + [("graphite furnace", TUBE[0] + 273, TUBE[1] + 273, STEEL), ("plasma, where one looks", *LOOK, "#86198F")]


@figure("a3-06-flame-furnace-plasma", size=(FULL, H), aspect="auto", kind="graph",
        alt="Five bars on a scale from 0 to 11,000 kelvin. The three flames lie between 1,970 and 3,070 kelvin, the furnace between 2,270 and 3,270, and the plasma between 6,000 and 8,000, "
            "with a mark at 10,000 for its foot. Two lines show the melting point of iron and the surface of the sun.")
def places(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 11000), (0, 5), box=(5.0, 1.05, 13.0, 5.6))
    f.axes("", "", "", "", xticks=(0, 2000, 4000, 6000, 8000, 10000), xticklabels=("0", "2{,}000", "4{,}000", "6{,}000", "8{,}000", "10{,}000"), yticks=(), grid=True, over=(0.2, 0))
    for k, (name, a, b, ink) in enumerate(ROWS):
        y = 4.5 - k
        (x0, y0), (x1, y1) = f(a, y - 0.27), f(b, y + 0.27)
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(ink, 0.55), color=ink, width=1.1)
        words(c, 4.8, (y0 + y1) / 2, name, pos="left")
    p = f(FOOT, 0.5)
    c.circle(p, 0.13, n=24, fill="#86198F", color="#86198F")
    words(c, p[0], p[1] + 0.42, "its foot", color="#86198F")
    for t, n in ((1811, "iron melts"), (5800, "surface of the sun")):
        c.path([f(t, 0), f(t, 5.05)], color=GREY, width=1.0, dash="dashed")
        words(c, f(t, 0)[0], 6.0, n, color="mutedtext")
    words(c, 9.0, 0.3, "temperature in kelvin", color="mutedtext")

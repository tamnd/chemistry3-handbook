"""A3, Chapter 6, fig:flm-share. The share of excited atoms of sodium, calcium and zinc against the temperature."""

import math

from _a3 import page
from _a3_06 import CALCIUM, share, words
from _a3_numbers import ZINC

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 3.0
LINES = (("sodium", 589.2935, "#A16207", "solid"), ("calcium", CALCIUM, "#0F6868", "dashed"), ("zinc", ZINC, "#1D4ED8", "solid"))
assert f"{share(CALCIUM, 2500):.1e}" == "3.7e-06" and f"{share(ZINC, 2500):.0e}" == "6e-12"


@figure("a3-06-share-against-temperature", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three rising curves of the share of excited atoms against the temperature from 1,500 to 8,000 kelvin, on a scale by powers of ten. Sodium lies highest, calcium below it and zinc lowest. "
            "At 2,500 kelvin they are far apart, and at 7,000 kelvin they are much closer.")
def curves(c):
    page(c, FULL, H)
    f = ph.Frame(c, (1500, 8000), (-14, 0), box=(1.7, 1.1, 11.4, 6.3))
    f.axes("", "", "", "", xticks=(2000, 3000, 4000, 5000, 6000, 7000, 8000), xticklabels=("2{,}000", "3{,}000", "4{,}000", "5{,}000", "6{,}000", "7{,}000", "8{,}000"),
           yticks=range(-14, 1, 2), yticklabels=[f"10^{{{k}}}" if k else "1" for k in range(-14, 1, 2)], grid=True)
    for name, nm, ink, dash in LINES:
        g = lambda t, nm=nm: math.log10(share(nm, t))
        start = next(t for t in range(1500, 8000, 10) if g(t) > -14)
        f.curve(g, start, 8000, color=ink, width=1.8, dash=dash)
        for t in (2500, 7000):
            c.circle(f(t, g(t)), 0.1, n=24, fill=ink, color="white", width=0.8)
        words(c, 11.75, f(8000, g(8000))[1] + {"sodium": 0.12, "calcium": -0.1, "zinc": -0.15}[name], name, pos="right", color=ink)
    for t, n in ((2500, "flame"), (7000, "plasma")):
        c.path([f(t, -14), f(t, 0)], color="muted", width=0.9, dash="dotted")
        words(c, f(t, 0)[0], 6.6, n, color="mutedtext")
    words(c, 6.55, 0.3, "temperature in kelvin", color="mutedtext")
    words(c, 0.2, 7.25, "share of excited atoms", pos="right", color="mutedtext")

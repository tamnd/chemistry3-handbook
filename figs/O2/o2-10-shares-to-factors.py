"""O2, Chapter 10, fig:dir-factors. Shares on an ordinary scale and factors on a scale in powers of ten, for three rings."""

import math

from _o2 import page
from _o2_10 import CENTRE, FACTOR, IN, OUT, say, shares, tint

from chb.figlib import FULL, figure

H = 3.5
COLOURS = (IN, OUT, CENTRE)
WORDS = {"toluene": ("219", "6.1", "450"), "anisole": (r"73\,000", "3.3", r"190\,000"), "chlorobenzene": ("0.035", "0.001", "0.16")}


@figure("o2-10-shares-to-factors", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two rows of bars for toluene, anisole and chlorobenzene. Above the shares in percent at ortho, meta and para: 49, 1, 50; 43, 0, 57; 30, 1, 69. Below the factors on a scale in powers of ten with a thick line at 1: 219, 6.1, 450; 73 000, 3.3, 190 000; 0.035, 0.001, 0.16. Those of chlorobenzene hang under the line.")
def bars(c):
    page(c, FULL, H)
    ys = lambda v: 6.1 + 2.0 * v / 70
    yf = lambda v: 2.65 + 0.42 * math.log10(v)
    for v in (0, 35, 70):
        c.segment((1.25, ys(v)), (13.3, ys(v)), color="ink" if v == 0 else "light", width=0.8 if v == 0 else 0.6)
        c.label((1.15, ys(v)), str(v), pos="left", gap=0)
    say(c, 0.1, 8.6, r"shares in \%", pos="right")
    for n in range(-3, 6):
        c.segment((1.25, yf(10.0 ** n)), (13.3, yf(10.0 ** n)), color="light", width=0.6)
        if n in (-3, 0, 3, 5):
            c.label((1.15, yf(10.0 ** n)), {0: "1", -3: "0.001"}.get(n, f"10^{n}"), pos="left", gap=0)
    say(c, 0.1, 5.25, "factor of one place", pos="right")
    for g, (name, f) in enumerate(FACTOR.items()):
        x0 = 1.9 + 3.95 * g
        for k, (v, share, colour) in enumerate(zip(f, shares(*f), COLOURS, strict=True)):
            x = x0 + 1.1 * k
            c.polygon([(x, ys(0)), (x + 0.75, ys(0)), (x + 0.75, ys(share)), (x, ys(share))], color=colour, width=0.8, fill=tint(colour, 0.4))
            say(c, x + 0.37, ys(share) + 0.24, f"{share:.0f}")
            c.polygon([(x, yf(1)), (x + 0.75, yf(1)), (x + 0.75, yf(v)), (x, yf(v))], color=colour, width=0.8, fill=tint(colour, 0.4))
            say(c, x + 0.37, yf(v) + (0.24 if v > 1 else -0.26), WORDS[name][k])
            c.text((x + 0.37, 5.75), r"\textit{" + "omp"[k] + "}", color=colour)
        say(c, x0 + 1.5, 0.3, name)
    c.segment((1.25, yf(1)), (13.3, yf(1)), color="ink", width=2.0)

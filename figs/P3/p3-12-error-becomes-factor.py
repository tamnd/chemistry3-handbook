"""P3, Chapter 12, fig:ext-error-becomes-factor. One kilojoule of doubt as a band around the constant."""

import math

from _p3_12 import BACK, GIBBS, constant, page, ph, rt, shift, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
FINE = [298.15 + k * (1500 - 298.15) / 200 for k in range(201)]
assert round(math.exp(1 / rt(298.15)), 2) == 1.50 and round(math.exp(1 / rt(1000)), 2) == 1.13


@figure("p3-12-error-becomes-factor", size=(FULL, 2.9), kind="graph",
        alt="The constant of the water-gas reaction against the temperature on a scale of powers of ten, as a line with a band around "
            "it. The band is a factor of 1.50 up and down at 298 K and 1.13 at 1000 K. Two enlarged pieces show its width.")
def band(c):
    page(c, FULL, 2.9)
    f = ph.Frame(c, (200, 1500), (-1, 5.5), box=(1.4, 1.0, 7.6, 6.4))
    f.axes("T", "K", "K", "", xticks=(300, 600, 900, 1200, 1500), yticks=range(-1, 6), yticklabels=("0.1", "1", "10", "100", "1000", "10⁴", "10⁵"))

    def lg(t, off=0.0):
        return math.log10(constant(shift(t) + off, t))

    edge = [f(t, lg(t, -1)) for t in FINE] + [f(t, lg(t, 1)) for t in reversed(FINE)]
    c.path(edge, closed=True, color=None, fill=tint(GIBBS, 0.6), layer=BACK)
    f.curve((FINE, [lg(t) for t in FINE]), color=GIBBS, width=1.2)
    for k, (t, factor) in enumerate(((298.15, 1.50), (1000, 1.13))):
        x, y = 9.8 + 2.1 * k, 3.9
        c.segment((x - 0.75, y), (x + 0.75, y), color=GIBBS, width=1.6)
        h = 6.0 * math.log10(factor)
        c.path([(x - 0.75, y - h), (x + 0.75, y - h), (x + 0.75, y + h), (x - 0.75, y + h)], closed=True, color=None, fill=tint(GIBBS, 0.6), layer=BACK)
        words(c, (x, y + h), f"× {factor:.2f}", pos="above", gap=3)
        words(c, (x, y - h), f"÷ {factor:.2f}", pos="below", gap=3)
        words(c, (x, 1.6), f"{t:.0f} K", color="mutedtext")
    words(c, (10.85, 6.35), "the band, enlarged", color="mutedtext")
    c.text((10.85, 0.75), "for $\\pm 1$ kJ/mol", color="mutedtext")

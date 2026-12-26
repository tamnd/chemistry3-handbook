"""P6, Chapter 13, fig:nei-opening. A closed tube with carbon dioxide just below and above 31 degrees."""

from _p6_13 import (
    BACK,
    DARK,
    FULL,
    GREY,
    MIDDLE,
    SMALL,
    STORE,
    densities,
    page,
    places,
    tint,
    words,
)
from chb.figlib import figure


@figure("p6-13-opening-line-that-vanishes", size=(FULL, 2.9), kind="drawing",
        alt="Three closed glass tubes with dots. At 25 °C the lower half is dense, 0.71 g/cm³, the upper half thin, 0.24, with a "
            "clear line between them. At 30 °C the halves are 0.59 and 0.35, and the line is weak. At 32 °C there is one fluid, "
            "0.47, and no line.")
def f(c):
    page(c, FULL, 2.9)
    def tube(x, name, low, high, line, seed):
        a, b, y0, y1 = x - 1.0, x + 1.0, 0.95, 6.05
        m = (y0 + y1) / 2
        shade = "#5B8DB8"
        for p, q, d in ((y0, m, low), (m, y1, high)):
            c.path([(a, p), (b, p), (b, q), (a, q)], closed=True, color=None, fill=tint(shade, 1 - 0.75 * d), layer=BACK)
        for i, (p, q, d) in enumerate(((y0, m, low), (m, y1, high))):
            for u, v in places(seed + i, round(40 * d * 4.6), a + 0.12, p + 0.1, b - 0.12, q - 0.1, 0.13):
                c.circle((u, v), 0.045, color=DARK, fill=DARK, width=0.2)
        if line:
            c.segment((a, m), (b, m), width=line)
        c.rounded_rect(a - 0.13, y0 - 0.13, b + 0.13, y1 + 0.13, 0.35, color=STORE, width=3.0)
        words(c, x, 0.32, name)
        return m
    cold, warm = densities(25), densities(30)
    assert [round(v, 2) for v in (*cold, *warm, MIDDLE)] == [0.71, 0.24, 0.59, 0.35, 0.47]
    for x, name, (low, high), line, seed in ((1.55, "25 °C", cold, 1.8, 1), (6.05, "30 °C", warm, 0.7, 3), (10.55, "32 °C", (MIDDLE, MIDDLE), 0, 5)):
        m = tube(x, name, low, high, line, seed)
        if line:
            words(c, x + 1.3, m + 1.2, f"{high:.2f}", pos="right")
            words(c, x + 1.3, m - 1.2, f"{low:.2f}", pos="right")
            words(c, x + 1.3, m + 1.75, "vapour", pos="right", size=SMALL, color=GREY)
            words(c, x + 1.3, m - 0.65, "liquid", pos="right", size=SMALL, color=GREY)
        else:
            words(c, x + 1.3, m, f"{MIDDLE:.2f}", pos="right")
            words(c, x + 1.3, m + 0.55, "one fluid", pos="right", size=SMALL, color=GREY)
    words(c, 13.3, 0.32, "g/cm³", pos="left", size=SMALL, color=GREY)

"""A3, Chapter 9, fig:clm-flame. A flame, a ring, and the current for three and for six atoms of carbon."""

from _a3_09 import DISTURB, STEEL, STREAM, WRONG, math, np, page, tint, words
from chb.figlib import FULL, figure

H = 3.0


@figure("a3-09-flame-counts-carbon", size=(FULL, H), kind="drawing",
        alt="Two flames, each on a nozzle with a ring above it and a wire to a meter. Three atoms of carbon a second go into the left flame and the "
            "needle shows 1. Six go into the right flame and the needle shows 2.")
def draw(c):
    page(c, FULL, H)
    for x, n in ((3.2, 3), (9.9, 6)):
        c.polygon([(x - 0.35, 1.5), (x + 0.35, 1.5), (x + 0.22, 2.7), (x - 0.22, 2.7)], fill=tint(STEEL, 0.4), color=STEEL, width=1.2)
        c.polygon([(x, 5.0), (x + 0.42, 3.7), (x + 0.24, 2.75), (x - 0.24, 2.75), (x - 0.42, 3.7)], fill=tint(DISTURB, 0.65), color=DISTURB, width=1.1)
        c.polygon([(x, 4.1), (x + 0.18, 3.4), (x + 0.1, 2.8), (x - 0.1, 2.8), (x - 0.18, 3.4)], fill="white", color=DISTURB, width=0.7)
        c.path([(x + 0.75 * math.cos(a), 5.3 + 0.2 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 50)], color="ink", width=1.8)
        c.path([(x + 0.75, 5.3), (x + 2.2, 5.3), (x + 2.2, 4.75)], color="ink", width=1.0)
        c.circle((x + 2.2, 3.9), 0.85, fill="white", color="ink", width=1.3)
        for j in range(4):
            a = math.radians(150 - 40 * j)
            c.segment((x + 2.2 + 0.68 * math.cos(a), 3.75 + 0.68 * math.sin(a)), (x + 2.2 + 0.8 * math.cos(a), 3.75 + 0.8 * math.sin(a)), color="ink", width=0.9)
        a = math.radians(150 - 40 * n / 3)
        c.arrow((x + 2.2, 3.55), (x + 2.2 + 0.72 * math.cos(a), 3.55 + 0.72 * math.sin(a)), color=WRONG, width=1.5)
        words(c, x + 2.2, 2.6, f"current {n // 3}")
        for j in range(n):
            c.circle((x - 1.95 + 0.27 * (j % 6), 1.95), 0.115, fill="ink", color="ink")
        c.arrow((x - 1.95, 1.6), (x - 0.5, 1.6), color=STREAM, width=1.2)
        words(c, x - 0.4, 0.9, f"{n} atoms of carbon a second")
    words(c, 3.2, 6.1, "a ring collects the charge")
    words(c, 9.9, 6.1, "twice the carbon")

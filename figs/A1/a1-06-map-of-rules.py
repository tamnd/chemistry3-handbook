"""A1, Chapter 6, fig:act-map. The error of three ways to treat the crowd, for table salt, by the ionic strength."""

import math

from _a1_06 import STRUT, W, davies, limiting, page, salt

from chb.figlib import FULL, figure

SHADES = ((0.01, "#D7EFE3", "below 1 %"), (0.05, "#FBE7B8", "1 to 5 %"), (0.2, "#F3B78A", "5 to 20 %"), (9e9, "#C9576B", "over 20 %"))
LEFT, RIGHTX, LO, HI = 3.05, W - 0.25, -4.0, math.log10(6.144)
WHERE = ((0.0006, "Amazon"), (0.0055, "Mississippi"), (0.154, "blood"), (0.72, "sea"), (6.144, "brine"))


def at(i):
    return LEFT + (RIGHTX - LEFT) * (math.log10(i) - LO) / (HI - LO)


@figure("a1-06-map-of-rules", size=(FULL, 2.45), aspect="auto", kind="map",
        alt="Three bars along the ionic strength from 0.0001 to 6.1 with shades for the error. Without a correction the error passes 5 percent near 0.002, with the limiting law near 0.04, with the "
            "rule of Davies near 0.4. Names above: Amazon, Mississippi, blood, sea, brine.")
def rules(c):
    page(c, FULL, 2.45)
    for i, name in WHERE:
        c.text((min(at(i), W - 0.55), 5.85), STRUT + name)
        c.segment((at(i), 5.6), (at(i), 1.75), color="ink", width=0.8, dash="dashed")
    n = 1200
    for k, (words, rule) in enumerate((("no correction", lambda i: 1.0), ("limiting law", lambda i: limiting(1, i)), ("Davies", lambda i: davies(1, i)))):
        top = 5.35 - 1.2 * k
        c.text((0.1, top - 0.45), STRUT + words, pos="right", gap=0)
        begin, was = LEFT, None
        for j in range(n + 1):
            i = 10 ** (LO + (HI - LO) * j / n)
            off = abs(rule(i) / salt(i) - 1)
            now = next(s for s, (lim, _, _) in enumerate(SHADES) if off < lim)
            if was is not None and (now != was or j == n):
                c.polygon([(begin, top - 0.9), (at(i), top - 0.9), (at(i), top), (begin, top)], fill=SHADES[was][1], color="white", width=0.8, layer=0)
                begin = at(i)
            was = now
    for t, words in ((1e-4, "0.0001"), (1e-3, "0.001"), (1e-2, "0.01"), (0.1, "0.1"), (1, "1")):
        c.segment((at(t), 1.95), (at(t), 1.8), color="ink", width=0.9)
        c.text((at(t), 1.5), words)
    c.segment((LEFT, 1.95), (RIGHTX, 1.95), color="ink", width=0.9)
    c.text((0.1, 1.5), STRUT + "in mol/L", pos="right", gap=0, color="mutedtext")
    c.text((0.1, 0.45), STRUT + "wrong by", pos="right", gap=0, color="mutedtext")
    for k, (_, ink, words) in enumerate(SHADES):
        x = 3.05 + 2.65 * k
        c.polygon([(x, 0.25), (x + 0.45, 0.25), (x + 0.45, 0.65), (x, 0.65)], fill=ink, color="ink", width=0.6)
        c.text((x + 0.5, 0.45), STRUT + words.replace("%", r"\%"), pos="right", gap=2)

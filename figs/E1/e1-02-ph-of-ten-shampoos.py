"""E1, Chapter 2, fig:hai-ph-shampoos. How many of 38 shampoos and of 64 soaps have a given pH (tarun2014)."""

from _e1 import MINUS, PLAIN, page
from _e1_02 import FILL, STRUT, tint

from chb.figlib import FULL, figure

SHAMPOOS = {4: 1, 5: 6, 6: 24, 7: 7}                     # from this pH to the next: how many of 38
SOAPS = {9: 53}                                          # of 64; the paper gives no groups for the other 11
assert sum(SHAMPOOS.values()) == 38


@figure("e1-02-ph-of-ten-shampoos", size=(FULL, 2.35), kind="graph",
        alt="Bars over a scale of pH from 4 to 10. Shampoos: 1 from 4 to 5, 6 from 5 to 6, 24 from 6 to 7, 7 from 7 to 8. Soaps: 53 of 64 from 9 to 10.")
def ph_of_shampoos(c):
    page(c, FULL, 2.35)

    def at(v):
        return 1.4 + 1.65 * (v - 4)

    y0, k = 1.25, 0.066
    for data, colour, words, x in ((SHAMPOOS, PLAIN, "38 shampoos", 5.2), (SOAPS, MINUS, "64 soaps", 8.92)):
        for v, n in data.items():
            c.path([(at(v) + 0.06, y0), (at(v + 1) - 0.06, y0), (at(v + 1) - 0.06, y0 + k * n), (at(v) + 0.06, y0 + k * n)], closed=True, color=colour, width=1.0, fill=tint(colour, 0.7), layer=FILL)
            c.text((at(v + 0.5), y0 + k * n + 0.25), str(n), color=colour)
        c.text((at(x), y0 + k * (max(data.values())) + (0.75 if x < 9 else -0.4)), STRUT + words, color=colour, pos="right" if x < 9 else "left", gap=0)
    c.arrow((at(4) - 0.4, y0), (at(10) + 0.6, y0), width=1.2)
    for v in range(4, 11):
        c.segment((at(v), y0 - 0.1), (at(v), y0), width=1.0)
        c.text((at(v), y0 - 0.36), str(v))
    c.text((at(7), 0.35), STRUT + "pH")
    c.path([(at(7), y0), (at(7), y0 + 3.9)], color="muted", width=0.8, dash="dashed")
    c.text((at(7) + 0.1, y0 + 3.8), STRUT + "pure water", pos="right", gap=0, color="mutedtext")

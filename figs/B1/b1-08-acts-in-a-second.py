"""B1, Chapter 8, fig:mmk-acts. Turnover numbers of ten enzymes or groups of enzymes on a scale of powers of ten."""

import math

from _b1 import PROTEIN, page, tint
from _b1_08 import dot, say
from chb.figlib import FULL, figure

ROWS = (("chymotrypsin", 0.14, None), ("pepsin", 0.50, None), ("enzyme that loads tRNA", 7.6, None), ("middle of all enzymes", 10, None),
        ("middle, central metabolism", 30, None), ("ribonuclease", 790, None), ("fumarase", 800, None), ("catalases", 54000, 833000),
        ("carbonic anhydrase", 400000, None), ("superoxide dismutase", 1e6, 1e7))      # 1/s: wikipediamichaelismenten2026, milo2015e, switala2002
LOW, HIGH = -1, 7


@figure("b1-08-acts-in-a-second", size=(FULL, 3.4), kind="graph",
        alt="Ten rows on a scale from 0.1 to 10 million acts in a second. Chymotrypsin 0.14, pepsin 0.5, an enzyme that loads tRNA 7.6, the middle of all enzymes 10, the middle of the central metabolism "
            "30, ribonuclease 790, fumarase 800, catalases 54,000 to 833,000, carbonic anhydrase 400,000, superoxide dismutase one to ten million.")
def draw(c):
    page(c, FULL, 3.4)
    x0, w, y0, step = 5.0, 8.0, 1.35, 0.68

    def at(v):
        return x0 + w * (math.log10(v) - LOW) / (HIGH - LOW)
    top = y0 + step * len(ROWS)
    for e in range(LOW, HIGH + 1):
        x = at(10.0 ** e)
        c.segment((x, y0), (x, top), color="light", width=0.7)
        c.text((x, y0), {-1: "0.1", 0: "1", 1: "10"}.get(e, rf"$10^{{{e}}}$"), pos="below", gap=4)
    c.segment((x0, y0), (x0 + w, y0), width=1.0)
    assert [a for _, a, _ in ROWS] == sorted(a for _, a, _ in ROWS) or ROWS[7][1] < ROWS[8][1]
    for k, (name, a, b) in enumerate(ROWS):
        y = top - step * (k + 0.5)
        middle = name.startswith("middle")
        say(c, (x0, y), name, "left", colour="ink", gap=6)
        colour = "ink" if middle else PROTEIN
        c.segment((x0, y), (at(a), y), color=tint(PROTEIN, 0.6), width=0.8, dash="dotted")
        if b:
            c.polygon([(at(a), y - 0.13), (at(b), y - 0.13), (at(b), y + 0.13), (at(a), y + 0.13)], fill=colour, color=None)
        else:
            dot(c, (at(a), y), colour, 0.12)
    say(c, (x0 + w / 2, 0.45), "acts in a second", "center", "mutedtext")

"""S13, Chapter 12, fig:dec-heaviest-on-the-map. The longest half-life for the elements with even proton numbers from 84 to 118."""

import math

from _s13 import page
from _s13_12 import DAY, HOUR, LIVE, MIN, YEAR

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

# IAEA, Live Chart of Nuclides, single values read on 2026-12-23: the isotope with the longest half-life of each element
LONGEST = {84: ("Po", 209, 124 * YEAR), 86: ("Rn", 222, 3.8235 * DAY), 88: ("Ra", 226, 1600 * YEAR), 90: ("Th", 232, 1.40e10 * YEAR),
           92: ("U", 238, 4.468e9 * YEAR), 94: ("Pu", 244, 8.13e7 * YEAR), 96: ("Cm", 247, 1.56e7 * YEAR), 98: ("Cf", 251, 898 * YEAR),
           100: ("Fm", 257, 100.5 * DAY), 102: ("No", 259, 58 * MIN), 104: ("Rf", 267, 1.3 * HOUR), 106: ("Sg", 269, 130.0),
           108: ("Hs", 278, 19 * MIN), 110: ("Ds", 282, 66.0), 112: ("Cn", 286, 660.0), 114: ("Fl", 290, 19.0), 116: ("Lv", 293, 0.095),
           118: ("Og", 294, 0.58e-3)}
LINES = {-3: "1 ms", 0: "1 s", 3: "17 min", 6: "12 d", 9: "32 y", 12: "32,000 y", 15: "32 million y", 18: "32 billion y"}
assert abs(1000 / 60 - 16.7) < 0.1 and abs(1e6 / DAY - 11.6) < 0.1 and abs(1e9 / YEAR - 31.7) < 0.1


@figure("s13-12-heaviest-on-the-map", size=(FULL, 3.1), kind="graph",
        alt="A graph of the longest half-life of an element against its proton number, for the even numbers from 84 to 118. Each line "
            "up is a thousand times longer. Thorium and uranium stand at the top with billions of years. From plutonium on the "
            "points go down: californium at hundreds of years, fermium at days, rutherfordium at an hour, flerovium at seconds, and "
            "oganesson under a thousandth of a second.")
def points(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (83, 119), (-4, 20), box=(2.3, 1.25, 12.8, 7.0))
    f.axes("", r"\text{Longest half-life}", "", "", xticks=range(84, 119, 4), yticks=list(LINES), yticklabels=[""] * len(LINES))
    for e, words in LINES.items():
        c.text(f(83, e) - (0.12, 0), words, pos="left", size="footnotesize")
    c.text((7.5, 0.45), "Proton number")
    pts = [(z, math.log10(t)) for z, (_, _, t) in LONGEST.items()]
    c.path(f.pts(*zip(*pts, strict=True)), color="muted", width=0.7, dash="dashed")
    for z, e in pts:
        c.point(f(z, e), color=LIVE, r=2.5)
        up = z not in (86, 102, 106, 110)
        c.label(f(z, e) + (0.05, 0.3 if up else -0.3), rf"\mathrm{{{LONGEST[z][0]}}}", pos="center", size="footnotesize")

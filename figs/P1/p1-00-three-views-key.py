"""P1, How to use this book, fig:p1-three-views-key. How to read the three views: one event, charcoal that burns."""

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib.particles import Vessel, molecule

COLOURS = "real"
BEFORE, AFTER = {"C": 4, "O2": 4}, {"CO2": 4}
ch.conserved(BEFORE, AFTER)
COAL = [(2.4, 2.2), (7.6, 2.2), (8.2, 3.5), (7.0, 5.2), (4.6, 5.6), (2.6, 4.8), (1.8, 3.2)]
GLOW = [(3.0, 2.8), (5.0, 2.6), (6.8, 2.9), (6.9, 4.0), (5.4, 4.8), (3.6, 4.4)]
assert round(12.011 + 2 * 15.999, 1) == 44.0


@figure("p1-00-three-views-key", size=(FULL, 2.6), panels=3, kind="three-views",
        alt="Charcoal burns, in three views. What you see: a black lump that glows red. What the particles do: a block of four carbon "
            "atoms and four molecules of oxygen before, four molecules of carbon dioxide after. What the symbols say: C solid and "
            "O2 gas give CO2 gas, and 12.0 grams and 32.0 grams give 44.0 grams.")
def key(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.0)
    see.path(COAL, closed=True, fill="#2B2B2E", color="ink", width=0.8)
    for k, colour in ((1.0, "#9C2A12"), (0.62, "#E0561E"), (0.3, "#F7B04A")):
        see.path([(5 + k * (x - 5), 3.6 + k * (y - 3.6)) for x, y in GLOW], closed=True, fill=colour, color=None)
    see.segment((0.8, 2.1), (9.2, 2.1), color="muted", width=1.0)
    see.text((5, 7.0), "it glows and gets smaller", size="small", gap=0)
    see.text((5, 1.1), "a camera can show it", size="small", color="muted")

    for i in range(2):
        for j in range(2):
            molecule(do, (1.4 + 0.92 * i, 5.75 + 0.92 * j), "C", r=0.46)
    ch.fill(do, Vessel((3.2, 5.1, 9.7, 8.7)), {"O2": 4}, r=0.42, seed=5, gap=0.35)
    do.arrow((5, 4.75), (5, 4.05), width=0.8)
    ch.fill(do, Vessel((0.3, 1.3, 9.7, 4.0)), AFTER, r=0.42, seed=4, gap=0.35)
    do.text((5, 0.7), "drawn, far too large", size="small", color="muted")

    symbols.label((5, 6.9), r"\mathrm{C(s)} + \mathrm{O_2(g)}", pos="center")
    symbols.arrow((5, 6.3), (5, 5.5), width=0.8)
    symbols.label((5, 4.9), r"\mathrm{CO_2(g)}", pos="center")
    symbols.text((5, 2.9), "12.0 g + 32.0 g = 44.0 g", size="small", gap=0)
    symbols.text((5, 0.7), "you can calculate with it", size="small", color="muted")

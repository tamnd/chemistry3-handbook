"""P1, Chapter 3, fig:lim-summary. Glass 5 at the end, in three views: calm, with acid that is left over."""

from _p1_03 import ACID, ACIDS, FOAM, SODA, SODA_G, molar, times, tumbler

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib.particles import Vessel

COLOURS = "real"

ALT = ("Three panels for glass 5. What you see: a calm glass of water. What the particles do: three hydrogencarbonate ions "
       "and six hydrogen ions before; three molecules of carbon dioxide, three of water and three hydrogen ions after. "
       "What the symbols say: the soda starts with 23.8 mmol, changes by minus 23.8 and ends at 0; the acid starts with "
       "15.6, changes by minus 7.9 and ends at 7.7.")
O = 0.78
SHAPES = {"HCO3-": [("C", 0, 0), ("O", 0, O), ("O", -0.866 * O, -0.5 * O), ("O", 0.866 * O, -0.5 * O),
                    ("H", 0.866 * O + 0.62, -0.5 * O + 0.24)]}


@figure("p1-03-summary-three-views", size=(FULL, 2.3), panels=3, alt=ALT, kind="three-views")
def summary_three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.6)
    tumbler(see, 5, 0.9, w=6.0, h=7.6, level=0.36, seed=4, k=2.8)
    see.text((5, 9.1), "calm", color="mutedtext")

    before, after = {"H+": 6, "HCO3-": 3}, {"CO2": 3, "H2O": 3, "H+": 3}
    ch.conserved(before, after)
    ch.fill(do, Vessel((0.3, 5.4, 9.7, 8.8)), before, r=0.38, seed=6, shapes=SHAPES, gap=0.3)
    ch.fill(do, Vessel((0.3, 0.2, 9.7, 3.7)), after, r=0.38, seed=3, gap=0.3)
    do.segment((0, 4.55), (10, 4.55), color="light", width=0.8)
    do.text((0.35, 9.15), "before", pos="right", gap=0, color="mutedtext")
    do.text((0.35, 4.1), "after", pos="right", gap=0, color="mutedtext")

    masses = {"NaHCO3": SODA_G, "C6H8O7": ACIDS[4]}
    runs = 1000 * times(masses, FOAM[0])
    start = {s: 1000 * m / molar(s) for s, m in masses.items()}
    change = {s: -FOAM[0][s] * runs for s in masses}
    end = {s: abs(round(start[s] + change[s], 9)) for s in masses}
    assert [round(v, 1) for v in (*start.values(), *change.values(), *end.values())] == [23.8, 15.6, -23.8, -7.9, 0, 7.7]
    for x, s, word, colour in ((6.4, "NaHCO3", "soda", SODA), (9.6, "C6H8O7", "acid", ACID)):
        symbols.text((x, 8.3), word, pos="left", gap=0, color=colour)
        for y, row in ((6.6, start), (5.1, change), (3.3, end)):
            symbols.label((x, y), f"{row[s]:.1f}" if row[s] else "0", pos="left", gap=0, color=colour)
    for y, word in ((6.6, "start"), (5.1, "change"), (3.3, "end")):
        symbols.text((0.3, y), word, pos="right", gap=0)
    symbols.segment((0.3, 4.2), (9.6, 4.2), width=0.8)
    symbols.text((9.6, 1.5), "in mmol", pos="left", gap=0, color="mutedtext")

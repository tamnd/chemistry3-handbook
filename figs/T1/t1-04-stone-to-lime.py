"""T1, Chapter 4, Section 6. fig:rxb-stone-to-lime. One unit of calcium carbonate splits into lime and carbon dioxide."""

from _t1 import arrow, page, words
from _t1_04 import card, mass, same

from chb.figlib import FULL, elements, figure
from chb.figlib import particles as pt

H = 2.7
IN, OUT = {"CaCO3": 1}, {"CaO": 1, "CO2": 1}
same(IN, OUT)
assert [round(mass({s: 1}), 1) for s in ("CaCO3", "CaO", "CO2")] == [100.1, 56.1, 44.0]


@figure("t1-04-stone-to-lime", size=(FULL, H), kind="particles",
        alt="Left, one unit of the stone: a calcium atom beside a carbon atom with three oxygen atoms, 100.1 grams per mole. An arrow with the word hot. Right, below, one unit of lime: calcium and one oxygen, 56.1. Above it a molecule of carbon dioxide goes up and away, 44.0.")
def way(c):
    page(c, FULL, H)
    card(c, 0.3, 1.2, 5.2, 6.4)
    r = 0.42
    elements.atom(c, (1.6, 4.0), "Ca", r=0.72, show="mark")
    for x, y in ((3.45, 4.75), (2.8, 3.62), (4.1, 3.62)):
        elements.atom(c, (x, y), "O", r=r, show="mark")
    elements.atom(c, (3.45, 4.0), "C", r=r, show="mark")
    words(c, 2.75, 1.85, "in the stone: 100.1 g/mol")
    arrow(c, [(5.5, 3.8), (7.5, 3.8)], width=1.8)
    words(c, 6.5, 4.2, "hot")
    card(c, 7.8, 0.3, 13.2, 2.9)
    elements.atom(c, (9.0, 1.6), "Ca", r=0.72, show="mark")
    elements.atom(c, (10.05, 1.6), "O", r=r, show="mark")
    words(c, 11.9, 1.6, ["lime:", "56.1 g/mol"])
    pt.molecule(c, (9.5, 4.4), "CO2", r=r)
    words(c, 12.0, 4.4, ["gas:", "44.0 g/mol"])
    c.arrow((9.5, 5.0), (9.5, 6.4), color="muted", width=1.4)

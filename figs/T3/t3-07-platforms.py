"""T3, Chapter 7, fig:cgr-platforms. Two molecules in the middle, and the products that lead away from them."""

from _t3 import GONE, MASS, ROUND, box, link, page, words
from _t3_07 import YOUNG

from chb.figlib import FULL, figure


@figure("t3-07-platforms", size=(FULL, 3.1), kind="drawing",
        alt="Sugar at the left leads to ethanol and to lactic acid. From ethanol arrows go to fuel, to ethene and polyethylene, and "
            "to a glycol for PET. From lactic acid arrows go to polylactide, to a solvent and to another glycol. Under ethanol it "
            "says no oxygen left, under lactic acid oxygen kept.")
def views(c):
    page(c, FULL, 3.1)
    s = box(c, 1.5, 3.95, 1.9, 0.9, "sugar", YOUNG, True)
    e = box(c, 5.5, 5.85, 2.3, 1.0, "ethanol", ROUND, True)
    la = box(c, 5.5, 2.05, 2.3, 1.0, "lactic acid", ROUND, True)
    link(c, s, e)
    link(c, s, la)
    for hub, names in ((e, ("a fuel", "ethene, then polyethylene", "a glycol, then PET")), (la, ("polylactide", "a solvent, ethyl lactate", "another glycol"))):
        for k, t in enumerate(names):
            link(c, hub, box(c, 10.7, hub[1] + 1.15 * (1 - k), 4.6, 0.8, t, MASS))
    words(c, 5.5, 4.95, "CO₂ has left", colour=GONE)
    words(c, 5.5, 1.15, "nothing has left", colour="mutedtext")

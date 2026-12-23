"""S15, Chapter 10, fig:lit-problem-litres. Litre boxes for the burning of methane, with the right side empty."""

from _s15 import page
from _s15_10 import F, litre, words

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

ch.conserved({"CH4": 3, "O2": 6}, {"CO2": 3, "H2O": 6})


@figure("s15-10-problem-litres", size=(FULL, 1.75), kind="particles",
        alt="Boxes of one litre. Left of the arrow: one box with three molecules of methane, and two boxes with three molecules of oxygen each. Right of the arrow: one empty box for carbon dioxide and two empty boxes for steam.")
def draw(c):
    page(c, FULL, 1.75)
    w, y = 1.75, 1.35
    for x, g, s in ((0.1, "CH4", 3), (2.45, "O2", 5), (4.3, "O2", 9)):
        litre(c, x, y, w, {g: 3}, seed=s, r=0.18)
    for x in (7.5, 9.85, 11.65):
        litre(c, x, y, w, None, open_=True)
    c.arrow((6.2, y + w / 2), (7.35, y + w / 2), width=1.2)
    for x in (2.15, 9.55):
        words(c, x, y + w / 2, "+")
    for x, t in ((0.97, "1 L of " + F["CH4"]), (4.25, "2 L of " + F["O2"]), (8.37, F["CO2"]), (11.6, F["H2O"] + ", steam")):
        words(c, x, 0.85, t)
    words(c, 6.73, 4.0, "all at the same temperature and pressure", color="mutedtext")

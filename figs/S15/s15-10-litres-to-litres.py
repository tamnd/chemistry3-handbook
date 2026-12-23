"""S15, Chapter 10, fig:lit-litres-to-litres. The large numbers count molecules and litres."""

from _s15 import MARK, page
from _s15_10 import F, litre, words

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

ch.conserved({"H2": 8, "O2": 4}, {"H2O": 8})


@figure("s15-10-litres-to-litres", size=(FULL, 2.3), kind="particles",
        alt="First row: two molecules of hydrogen and one molecule of oxygen give two molecules of water. Second row: two litres of hydrogen and one litre of oxygen give two litres of steam, with four molecules in each litre box.")
def draw(c):
    page(c, FULL, 2.3)
    for x, t in ((1.95, f"2 {F['H2']}"), (4.15, "+"), (5.5, F["O2"]), (7.45, r"$\longrightarrow$"), (10.6, f"2 {F['H2O']}")):
        words(c, x, 5.35, t)
    for x, t in ((1.95, "2 molecules"), (5.5, "1 molecule"), (10.6, "2 molecules")):
        words(c, x, 4.8, t, color=MARK)
    w, y = 1.88, 1.35
    for x, g, s, r in ((0.05, "H2", 7, 0.22), (2.0, "H2", 9, 0.22), (4.55, "O2", 12, 0.22), (8.6, "H2O", 31, 0.19), (10.55, "H2O", 36, 0.19)):
        litre(c, x, y, w, {g: 4}, seed=s, r=r, gap=0.1)
    words(c, 4.2, y + w / 2, "+")
    c.arrow((6.75, y + w / 2), (8.2, y + w / 2), width=1.2)
    for x, t in ((1.95, "2 L"), (5.5, "1 L"), (10.6, "2 L of steam")):
        words(c, x, 0.85, t, color=MARK)

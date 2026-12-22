"""P1, Chapter 14, fig:sti-boiling-boxes. Six molecules of water, and four guesses at what comes out when they boil."""

from _p1_14 import HOT

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

START = {"H2O": 6}
GUESS = (("A", {"H": 12, "O": 6}, 5, "12 H and 6 O"), ("B", {"H2": 6, "O2": 3}, 3, r"$\mathrm{6\,H_2}$ and $\mathrm{3\,O_2}$"),
         ("C", {"H2O": 3}, 4, r"$\mathrm{3\,H_2O}$, the rest is gone"), ("D", {"H2O": 6}, 9, r"$\mathrm{6\,H_2O}$, far apart"))
SHAPES = {"H": [("H", 0, 0)], "O": [("O", 0, 0)]}
assert ch.conserved(START, GUESS[0][1]) == ch.conserved(START, GUESS[1][1]) == ch.conserved(START, GUESS[3][1])


@figure("p1-14-boiling-boxes", size=(FULL, 3.2), kind="particles",
        alt="On the left a box with six water molecules that touch, the liquid. An arrow with the word heat leads to four "
            "boxes. A has 12 loose hydrogen and 6 loose oxygen atoms. B has 6 hydrogen molecules and 3 oxygen molecules. "
            "C has 3 water molecules. D has 6 water molecules far apart.")
def boiling_boxes(c):
    ch.fill(c, ch.box(c, 0.6, 4.9, 5.6, 9.2), START, r=0.45, state="liquid", seed=4)
    c.text((3.1, 4.2), r"$\mathrm{6\,H_2O}$, the liquid")
    c.arrow((6.8, 7.0), (9.4, 7.0), color=HOT, width=1.8)
    c.text((8.1, 7.8), "heat", color=HOT)
    for i, (name, inside, seed, words) in enumerate(GUESS):
        x, y = 10.6 + 9.6 * (i % 2), 7.6 - 7.6 * (i // 2)
        ch.fill(c, ch.box(c, x, y, x + 8.6, y + 5.6), inside, r=0.45, seed=seed)
        c.text((x + 4.3, y - 0.7), f"{name}: {words}")
    ch.not_to_scale(c, (3.1, 3.1))
    c.view(-0.1, 28.9, -1.3, 13.4)

"""B1, Chapter 3, fig:ami-cysteine. L-serine and L-cysteine in the same shape, with the ranks of the R and S rule."""

from _b1 import GROUPS, STRUT, page
from _b1_03 import hand, star

from chb.figlib import WIDE, figure, tint

RANKS = {"serine": (("NH3+", 1), ("COO-", 2), ("CH2OH", 3)), "cysteine": (("NH3+", 1), ("CH2SH", 2), ("COO-", 3))}


@figure("b1-03-cysteine-exception", size=(WIDE, 1.85), kind="structure",
        alt="Wedge drawings of L-serine and L-cysteine. Both have COO- at the top, NH3+ at the left, the side chain on a "
            "dashed bond at the right and H on a wedge. In serine the ranks are 1 for NH3+, 2 for COO- and 3 for CH2OH, and the name has the letter S. In cysteine they are "
            "1 for NH3+, 2 for CH2SH and 3 for COO-, and the name has the letter R.")
def draw(c):
    page(c, WIDE, 1.85)
    for x, name, letter in ((2.6, "serine", "S"), (8.0, "cysteine", "R")):
        side = "CH2OH" if name == "serine" else "CH2SH"
        groups = [(100, "COO-", 0), (205, "NH3+", 0), (-10, side, -1), (290, "H", 1)]
        assert hand(groups) == "L"
        y = 2.2
        star(c, x, y, groups, arm=0.95, colours={side: GROUPS["polar"]})
        spot = {"COO-": (x - 0.55, y + 1.0), "NH3+": (x - 1.15, y - 0.95), side: (x + 1.6, y - 0.62)}
        for word, rank in RANKS[name]:
            c.circle(spot[word], 0.2, n=40, fill=tint("accent", 0.8), color="accent", width=0.9)
            c.text(spot[word], str(rank), color="accent")
        c.text((x, 0.45), STRUT + rf"L-{name} is \textit{{{letter}}}")

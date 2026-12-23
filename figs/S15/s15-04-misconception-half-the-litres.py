"""S15, Chapter 4, fig:kar-misconception-half-the-litres. One litre and one litre: the sentence says one, and the litres say two."""

from _s15 import MARK, STRUT, page
from _s15_04 import litre

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

N, W = 6, 1.95
SHAPES = {"H2Cl2": [("Cl", -0.33, -0.2), ("Cl", 0.33, -0.2), ("H", -0.3, 0.42), ("H", 0.3, 0.42)]}
ch.conserved({"H2": N, "Cl2": N}, {"H2Cl2": N})
ch.conserved({"H2": N, "Cl2": N}, {"HCl": 2 * N})


@figure("s15-04-misconception-half-the-litres", size=(0.95 * FULL, 2.3), kind="particles",
        alt="Two rows of boxes, each box one litre. Upper row, the sentence: 6 H2 and 6 Cl2 give one box with 6 molecules H2Cl2, and a cross stands beside it. Lower row, the litres: 6 H2 and 6 Cl2 give two boxes with 6 molecules HCl each.")
def two(c):
    page(c, 0.95 * FULL, 2.3)
    for y, said in ((3.35, ["the", "sentence"]), (0.45, ["the", "litres"])):
        for k, t in enumerate(said):
            c.text((0.1, y + W / 2 + 0.21 - 0.42 * k), STRUT + t, pos="right", color=MARK)
        litre(c, 1.9, y, W, {"H2": N}, seed=3, r=0.2)
        c.text((4.12, y + W / 2), "+", size="large")
        litre(c, 4.4, y, W, {"Cl2": N}, seed=8, r=0.2)
        c.arrow((6.5, y + W / 2), (7.6, y + W / 2), width=1.3)
    litre(c, 7.8, 3.35, W, {"H2Cl2": N}, seed=4, r=0.16, shapes=SHAPES)
    for s in (1, -1):
        c.segment((10.25, 4.325 - 0.3 * s), (10.85, 4.325 + 0.3 * s), color="#B91C1C", width=2.0)
    for k in range(2):
        litre(c, 7.8 + 2.07 * k, 0.45, W, {"HCl": N}, seed=11 + k, r=0.2)

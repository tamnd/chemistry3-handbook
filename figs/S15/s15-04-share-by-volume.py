"""S15, Chapter 4, fig:kar-share-by-volume. The same litres with six molecules in each: hydrogen splits, and steam gets both halves."""

from _s15 import MARK, page
from _s15_04 import litre

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

N, W = 6, 2.05
ch.conserved({"H2": N, "Cl2": N}, {"HCl": 2 * N})
ch.conserved({"H2": 2 * N, "O2": N}, {"H2O": 2 * N})


def row(c, y, left, right, seed):
    x = 0.1
    for k, g in enumerate(left):
        litre(c, x, y, W, {g: N}, seed=seed + k, r=0.2)
        x += W + 0.12
        if k + 1 < len(left) and left[k + 1] != g:
            c.text((x + 0.18, y + W / 2), "+", size="large")
            x += 0.48
    c.arrow((x + 0.1, y + W / 2), (x + 1.0, y + W / 2), width=1.3)
    x += 1.2
    for k, g in enumerate(right):
        litre(c, x, y, W, {g: N}, seed=seed + 5 + k, r=0.2)
        x += W + 0.12


@figure("s15-04-share-by-volume", size=(FULL, 2.55), kind="particles",
        alt="Two rows of boxes, each box one litre with six molecules. Upper row: a box of H2 and a box of Cl2 give two boxes of HCl. So 6 molecules of hydrogen are in 12 molecules of hydrogen chloride. "
            "Lower row: two boxes of H2 and a box of O2 give two boxes of H2O. So 12 molecules of hydrogen are in 12 molecules of steam.")
def shared(c):
    page(c, FULL, 2.55)
    row(c, 4.25, ("H2", "Cl2"), ("HCl", "HCl"), 21)
    row(c, 0.75, ("H2", "H2", "O2"), ("H2O", "H2O"), 41)
    c.label((6.73, 3.75), r"6\ \mathrm{H_2}\ \text{are shared out to}\ 12\ \mathrm{HCl}\text{: one half for each}", pos="center", color=MARK)
    c.label((6.73, 0.3), r"12\ \mathrm{H_2}\ \text{go into}\ 12\ \mathrm{H_2O}\text{: both halves for each}", pos="center", color=MARK)

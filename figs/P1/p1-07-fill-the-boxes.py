"""P1, Chapter 7, fig:per-fill-the-boxes. Carbon, oxygen and iron with their electrons in boxes, in the order of filling."""

from _p1_07 import BLOCK, boxes, fill, hund, measured

from chb.figlib import FULL, figure, tint
from chb.figlib import elements as el


@figure("p1-07-fill-the-boxes", size=(FULL, 2.4), kind="drawing",
        alt="Boxes in the order 1s, 2s, 2p, 3s, 3p, 4s, 3d. Carbon has 2, 2 and two single electrons in 2p. Oxygen has 2, 2 and four in "
            "2p, one pair and two single. Iron has 2, 2, 6, 2, 6, 2 and six in 3d, one pair and four single.")
def fill_the_boxes(c):
    alone = {}
    for row, s in enumerate(("Fe", "O", "C")):
        z, y, x = el.element(s).number, 1.75 * row, 1.1
        assert fill(z) == measured(s)
        c.label((0.8, y + 0.29), rf"_{{{z}}}\mathrm{{{s}}}", pos="left", gap=2)
        for name, n in fill(z).items():
            held = hund(name, n)
            alone[s] = alone.get(s, 0) + sum(v == 1 for v in held)
            x = boxes(c, x, y, held, name, u=0.56, fill_box=tint(BLOCK[name[1]], 0.86)) + 0.22
        c.text((x + 0.1, y + 0.29), f"{alone[s]} unpaired", pos="right", size="small")
    assert alone == {"C": 2, "O": 2, "Fe": 4}
    c.view(-0.4, 14.6, -0.65, 4.4)

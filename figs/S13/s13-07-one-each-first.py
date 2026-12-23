"""S13, Chapter 7, fig:roo-one-each-first. Carbon, nitrogen and oxygen: one electron in each room first."""

from _s13 import page
from _s13_07 import cross

from chb.figlib import FULL, boxes, figure

ROWS = (("C", "carbon", "1s2 2s2 2p2", "two rooms with one each"), ("N", "nitrogen", "1s2 2s2 2p3", "three rooms with one each"),
        ("O", "oxygen", "1s2 2s2 2p4", "now a second one has to come in"))


@figure("s13-07-one-each-first", size=(FULL, 2.6), kind="orbital",
        alt="Boxes of 1s, 2s and 2p for three atoms. Carbon has two boxes of 2p with one arrow each and one empty box. Nitrogen has one arrow in each of "
            "the three. Oxygen has two arrows in the first box and one in each of the others. A last row shows carbon with both electrons in one box "
            "of 2p and a cross: this costs more energy.")
def three(c):
    page(c, FULL, 2.6)
    for k, (s, name, config, words) in enumerate(ROWS):
        y = 5.55 - 1.45 * k
        boxes.draw(c, config, of=s, at=(0.4, y), title=name, space=1.9, mark={"2p": (4,)} if s == "O" else None)
        c.text((7.5, y + boxes.SIDE / 2), words, pos="right")
    y = 0.95
    c.segment((0.4, 2.07), (13.0, 2.07), color="muted", width=0.5, dash="dashed")
    row = boxes.draw(c, "1s2 2s2 2p2", of="C", at=(0.4, y), title="carbon", space=1.9, arrows={"2p": "ud - -"}, excited=True)
    cross(c, row.right + 0.4, y + boxes.SIDE / 2, s=0.2, width=2.2)
    c.text((7.5, y + boxes.SIDE / 2), "a pair first: this costs more energy", pos="right", color="#BE123C")

"""O1, Chapter 2, fig:drw-five-ways. One molecule in five drawings: turned on the paper, seen from behind, and turned about
single bonds."""

from _o1_02 import STRUT, has, moved, page, record, skeleton
from chb.figlib import FULL, figure

H = 3.1
DRUG = has(record("ibuprofen"), "acid")
FIVE = (("1", {}, (2.5, 6.25)), ("2", {"turn": 90}, (6.8, 3.9)), ("3", {"flip": True, "turn": 30}, (11.3, 5.65)),
        ("4", {"swing": ((8, 9), (4, 2)), "turn": -30}, (2.7, 1.5)), ("5", {"swing": ((8, 9), (9, 11)), "turn": 150}, (10.9, 1.4)))


@figure("o1-02-same-molecule-five-ways", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Five skeletons that look different. Each has one flat ring, a short chain with a fork at one side, and COOH on a corner "
            "with a CH3 at the other side. They are five drawings of one molecule.")
def same_molecule_five_ways(c):
    page(c, FULL, H)
    for name, way, p in FIVE:
        d = skeleton(c, moved(DRUG, **way), p, bond=0.6)
        c.text((d.box[0] - (0.35 if name == "2" else 0.1), d.box[3] + 0.05), STRUT + rf"\textbf{{{name}}}", color="accent")

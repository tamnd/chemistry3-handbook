"""O1, Chapter 2, fig:drw-trainer. Six skeletons to read against the clock. The moving figure is
interactive/half-minute-trainer."""

from _o1_02 import STRUT, has, moved, page, record, skeleton
from chb.figlib import FULL, figure

H = 3.5
SIX = (("A", has(record("aspirin"), "acid", "ester"), 0), ("B", has(record("paracetamol"), "amide", "alcohol"), 0),
       ("C", has(record("caffeine"), "amide", "amide", "amine", "amine"), 30), ("D", has(record("menthol"), "alcohol"), 0),
       ("E", has(record("propranolol"), "alcohol", "amine", "ether"), 0), ("F", has(record("oleic-acid"), "acid", "double"), 30))
AT = ((2.2, 7.55), (6.7, 7.5), (11.3, 7.5), (2.4, 4.75), (9.4, 4.75), (6.4, 1.75))


@figure("o1-02-half-minute-trainer", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Six skeletons with the letters A to F. A, B and C have flat rings with letters on them. D is a ring of six with an OH and two "
            "branches. E has two joined flat rings and a chain with O, OH and NH. F is a long chain with one double bond and COOH at its end.")
def half_minute_trainer(c):
    page(c, FULL, H)
    for (name, mol, turn), p in zip(SIX, AT, strict=True):
        d = skeleton(c, moved(mol, turn), p, bond=0.6 if name != "F" else 0.58)
        c.text((d.box[0] - 0.3, d.box[3] - 0.1), STRUT + rf"\textbf{{{name}}}", color="accent")

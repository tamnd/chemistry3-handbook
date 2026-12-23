"""O1, Chapter 2, fig:drw-check-mark. Three skeletons without colour, for a check question."""

from _o1_02 import STRUT, has, page, record, skeleton
from chb.figlib import FULL, figure

H = 3.0
THREE = ((2.4, 5.7, "menthol", ("alcohol",), "A"), (9.3, 5.7, "benzocaine", ("ester", "amine"), "B"), (6.4, 2.0, "capsaicin", ("alcohol", "ether", "amide", "double"), "C"))


@figure("o1-02-check-mark-the-groups", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three skeletons with the letters A, B and C and no colours.")
def check_mark_the_groups(c):
    page(c, FULL, H)
    for x, y, file, kinds, name in THREE:
        d = skeleton(c, has(record(file), *kinds), (x, y), bond=0.72)
        c.text((d.box[0] - 0.1, d.box[3] + 0.1), STRUT + rf"\textbf{{{name}}}", color="accent")

"""O1, Chapter 2, fig:drw-problem-leaflet. A problem: five drawings from leaflets, and one of them gives gas with baking soda."""

from _o1_02 import groups, moved, page, record, skeleton
from chb.figlib import FULL, figure

H = 2.95
FIVE = (("A", "metronidazole", 0, 1.9, 5.5), ("B", "diclofenac", 0, 6.4, 5.2), ("C", "paracetamol", 0, 11.2, 5.6), ("D", "benzocaine", 0, 2.7, 1.4),
        ("E", "atenolol", 0, 9.4, 1.4))


@figure("o1-02-problem-leaflet", size=(FULL, H), aspect="auto", kind="structure",
        alt="Five skeletons. A is a ring with two N, a nitro group and an OH. B has two rings, two Cl, an NH and COOH. C is a ring with OH and an "
            "amide. D is a ring with an amine and an ester. E is a long molecule with an amide, an ether, an OH and an amine.")
def problem_leaflet(c):
    page(c, FULL, H)
    assert [any(k == "acid" for k, _ in groups(record(f))) for _, f, *_ in FIVE] == [False, True, False, False, False]
    for letter, file, turn, x, y in FIVE:
        b = skeleton(c, moved(record(file), turn), (x, y), bond=0.6).box
        c.text((b[0] - 0.1, b[3] + 0.1), rf"\textbf{{{letter}}}", color="accent")

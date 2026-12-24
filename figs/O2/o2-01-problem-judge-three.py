"""O2, Chapter 1, fig:mov-problem-judge. Three drawings of the first step of ammonia with acetone."""

from _o2 import bent, page
from _o2_01 import fewer, frame, tag

from chb.figlib import FULL, figure, molecules

H = 1.45
M = molecules.mechanism("mechanisms/ammonia-and-acetone.yaml")


@figure("o2-01-problem-judge-three", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Ammonia and acetone three times. A: a curved arrow from the carbon atom of C=O to nitrogen, and one from the double bond to oxygen. B: an arrow from the lone pair of nitrogen to carbon, and one from the double bond to oxygen. "
            "C: an arrow from the lone pair of nitrogen to carbon, and one from the bond between carbon and a CH3 group to this CH3 group.")
def judge(c):
    page(c, FULL, H)
    for k, x in enumerate((0.3, 4.75, 9.2)):
        rec = fewer(M, 1, arrows=([((4, 6), (6,))], [((2,), (2, 4)), ((4, 6), (6,))], [((2,), (2, 4)), ((4, 5), (5,))])[k])
        at, _ = frame(c, rec, 1, x, 1.35, pin=4, bond=0.9, letters=(3, 4, 5))
        if k == 0:
            bent(c, at(4) + (-0.2, 0.15), at(2) + (0.42, 0.12), rise=-0.35)
        tag(c, "ABC"[k], x + 0.05, 3.4)

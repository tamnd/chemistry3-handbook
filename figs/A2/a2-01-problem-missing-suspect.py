"""A2, Chapter 1, fig:clu-missing. Seven drawings for C4H10O from a notebook: two of them are butan-2-ol, for exr:clu-one-twice."""

from _a2 import page
from _a2_01 import draw
from _a2_evidence import card

from chb.figlib import FULL, figure, molecules

H = 1.95
PAGE = (("butan-1-ol", False), ("butan-2-ol", False), ("2-methylpropan-1-ol", False), ("ethoxyethane", False), ("butan-2-ol", True), ("2-methylpropan-2-ol", False), ("1-methoxypropane", False))
for _r, _ in PAGE:
    assert molecules.structure(f"structures/{_r}.yaml").counts == {"C": 4, "H": 10, "O": 1}


@figure("a2-01-problem-missing-suspect", size=(FULL, H), aspect="auto", kind="structure",
        alt="Seven cards with skeletal formulas. 1: a chain of four with OH at its end. 2: a chain of four with OH on the second carbon from the left. 3: a branched chain with OH at an end. 4: two "
            "carbons, O, two carbons. 5: a chain of four with OH on the second carbon from the right. 6: a carbon with three CH3 and OH. 7: one carbon, O, three carbons.")
def missing(c):
    page(c, FULL, H)
    for k, (r, behind) in enumerate(PAGE):
        x, y = (1.74 + 3.32 * k, 3.7) if k < 4 else (2.38 + 4.34 * (k - 4), 1.25)
        card(c, x, y, 3.2 if k < 4 else 4.2, 2.3, number=k + 1)
        draw(c, r, x + 0.1, y, bond=0.62, flip=behind)

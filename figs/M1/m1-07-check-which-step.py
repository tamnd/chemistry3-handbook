"""M1, Chapter 7: check which step."""

from _m1_07 import page, panel, scheme, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import Canvas


H = 1.6
SMALL = 0.56


@figure("m1-07-check-which-step", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three drawings with half arrows and the letters 1, 2 and 3. In 1, a molecule with two nitrogen atoms in its middle breaks at both sides. In 2, a "
            "chain end with a dot and a molecule with a double bond. In 3, two chain ends with dots, and a hydrogen atom between them.")
def which_step(c):
    page(c, FULL, H)
    for k, (name, x, w, rest) in enumerate((("aibn-breaks", 0.25, 4.5, ()), ("polystyrene-end-and-styrene", 5.05, 3.7, (1,)),
                                            ("polystyrene-end-takes-a-hydrogen-atom", 9.1, 4.25, (1, 39)))):
        panel(c, x, 0.15, x + w, 3.9)
        wide = _wide(name)
        d, _ = scheme(c, name, 1, x + (w - wide) / 2, 1.75, bond=SMALL, rest=rest)
        words(c, x + 0.3, 3.55, str(k + 1), "ink")


def _wide(name):
    d, _ = scheme(Canvas(), name, 1, 0, 0, bond=SMALL)
    return d.box[2] - d.box[0]

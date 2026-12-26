"""O2, Chapter 12, fig:amn-check-class. Five molecules with a nitrogen atom, for the questions."""

from _o2_12 import mole, page, tag

from chb.figlib import FULL, figure

H = 1.5
ROW = (("butan-1-amine", 1.45, {}), ("tripropylamine", 4.45, {}), ("n-propylethanamide", 7.35, {}), ("morpholine", 10.05, {}), ("2-methylpropan-2-amine", 12.35, {}))


@figure("o2-12-check-class-and-shape", size=(FULL, H), aspect="auto", kind="structure",
        alt="Five skeletal formulas with letters. A: a chain of four carbon atoms with NH2 at its end. B: a nitrogen atom with three chains of three. C: a chain of three on an NH group beside a C=O with "
            "a methyl group. D: a ring of six with NH and O at opposite places. E: NH2 on a carbon atom with three methyl groups.")
def shapes(c):
    page(c, FULL, H)
    for k, (name, x, kw) in enumerate(ROW):
        mole(c, name, x, 2.35, 0.5, color="ink", **kw)
        tag(c, x, 0.4, "ABCDE"[k])

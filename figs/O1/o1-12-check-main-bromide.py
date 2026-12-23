"""O1, Chapter 12, fig:rad-check-bromide. A check question: where does bromine go in four alkanes?"""

from _o1_12 import page, put, skeletal, words

from chb.figlib import FULL, figure

H = 1.6
FOUR = [("butane", 1.0), ("2-methylbutane", 4.0), ("2-2-dimethylpropane", 7.6), ("ethylbenzene", 10.4)]


@figure("o1-12-check-main-bromide", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four skeletal formulas. A: butane. B: 2-methylbutane. C: 2,2-dimethylpropane. D: ethylbenzene.")
def check_main_bromide(c):
    page(c, FULL, H)
    for (name, x), letter in zip(FOUR, "ABCD"):
        d = put(c, lambda cc, p: skeletal(cc, name, p, bond=0.8), x, 2.3)
        words(c, (d.box[0] + d.box[2]) / 2, 0.45, letter, "accent")

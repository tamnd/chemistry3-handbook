"""A2, Chapter 14, fig:cld-answers-three. The structures of the last eight files, for the solutions only."""

from _a2 import page
from _a2_14 import answers

from chb.figlib import FULL, figure

H = 2.5


@figure("a2-14-answers-23-30", size=(FULL, H), aspect="auto", kind="drawing",
        alt="The skeletal formulas of files 23 to 30, with the number of the file on each card. File 28 has two cards, because its data cannot part the "
            "two.")
def answers_23_30(c):
    page(c, FULL, H)
    cards = (("23", "2-hydroxy-4-methylbenzoic-acid"), ("24", "3-4-hydroxyphenyl-propanoic-acid"), ("25", "pentyl-benzoate"), ("26", "2-bromonaphthalene"),
             ("27", "1-4-methylpyridin-2-yl-ethanone"), ("28", "4-prop-1-en-2-yl-cyclohex-1-ene-1-carbaldehyde"),
             ("or 28", "5-prop-1-en-2-yl-cyclohex-1-ene-1-carbaldehyde"), ("29", "3e-4-2-6-6-trimethylcyclohex-1-en-1-yl-but-3-en-2-one"), ("30", "4-propan-2-yl-benzoic-acid"))
    answers(c, cards, 0.05, 13.41, 6.32, (4.45, 2.1), 3)

"""A2, Chapter 14, fig:cld-answers-two. The twelve structures, for the solutions only."""

from _a2 import page
from _a2_14 import answers

from chb.figlib import FULL, figure

H = 2.35


@figure("a2-14-answers-11-22", size=(FULL, H), aspect="auto", kind="drawing",
        alt="The skeletal formulas of files 11 to 22, with the number of the file on each card.")
def answers_11_22(c):
    page(c, FULL, H)
    names = ("4-methylbenzaldehyde", "3-methylbenzaldehyde", "2-methylbenzaldehyde", "1-4-hydroxyphenyl-ethanone", "methylparaben", "4-methoxybenzoic-acid",
             "2-hydroxybenzaldehyde", "nonanal", "4-formylbenzoic-acid", "5-methylfuran-2-carbaldehyde", "1-pyridin-2-yl-ethanone", "3-5-5-trimethylcyclohex-2-en-1-one")
    answers(c, [(str(k + 11), n) for k, n in enumerate(names)], 0.05, 13.41, 5.92, (3.34, 1.95), 4)

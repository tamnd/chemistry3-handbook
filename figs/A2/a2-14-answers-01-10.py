"""A2, Chapter 14, fig:cld-answers-one. The ten structures, for the solutions only."""

from _a2 import page
from _a2_14 import answers

from chb.figlib import FULL, figure

H = 1.75


@figure("a2-14-answers-01-10", size=(FULL, H), aspect="auto", kind="drawing",
        alt="The skeletal formulas of the ten warm-up files, with the number of the file on each card.")
def answers_01_10(c):
    page(c, FULL, H)
    names = ("prop-2-yn-1-ol", "2-methylpropanoic-acid", "butanoic-acid", "2-methylbuta-1-3-diene", "methyl-3-bromopropanoate", "benzyl-alcohol", "4-methylphenol",
             "2-methylphenol", "4-chlorobenzaldehyde", "3-methylbut-2-enal")
    answers(c, [(str(k + 1), n) for k, n in enumerate(names)], 0.05, 13.41, 4.42, (2.67, 2.2), 5)

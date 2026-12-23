"""O1, Chapter 9, fig:eli-check-circle. Four shapes of 2-bromo-3-methylpentane."""

from _o1_09 import circle, page, words

from chb.figlib import FULL, figure


@figure("o1-09-check-which-circle", size=(FULL, 1.6), kind="structure",
        alt="Four Newman circles of 2-bromo-3-methylpentane, A to D, each with Br at the top in front. Behind, the hydrogen atom stands at 60 degrees in A, at 180 degrees in B, "
            "close behind Br in C, and at 300 degrees in D.")
def which(c):
    page(c, FULL, 1.6)
    for k, angle in enumerate((60, 180, 0, 300)):
        x = 1.75 + 3.35 * k
        circle(c, (x, 1.9), ("Br", "CH3", "H"), ("H", "Et", "CH3"), angle, r=0.5, reach=1.08)
        words(c, x - 1.35, 3.6, "ABCD"[k])

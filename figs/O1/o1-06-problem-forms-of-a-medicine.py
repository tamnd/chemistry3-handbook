"""O1, Chapter 6, fig:mir-problem-medicine. Sertraline as it is in the medicine."""

from _o1_06 import mid, named, page, words

from chb.figlib import FULL, figure, molecules

W = 0.8 * FULL


@figure("o1-06-problem-forms-of-a-medicine", size=(W, 2.5), aspect="auto", kind="structure",
        alt="The skeletal formula of sertraline: two rings that share a side, a ring with two chlorine atoms on a broken wedge at one end, and a group NH with a "
            "methyl group on a broken wedge at the other end. Under it: (1S,4S)-sertraline.")
def problem(c):
    page(c, W, 2.5)
    mid(c, molecules.structure("structures/sertraline.yaml"), 5.4, 3.6, 0.85)
    c.fixed = 0
    words(c, 5.4, 0.4, named("1S,4S", "sertraline"))

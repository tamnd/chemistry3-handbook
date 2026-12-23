"""O1, Chapter 13, fig:oxy-two-answers. 2,2-Dimethyloxirane and methanol, with a base and with an acid."""

from _o1_13 import IN, OUT, arrow, lines, page, ring, shape, words

from chb.figlib import FULL, figure

H = 2.7


@figure("o1-13-one-ring-two-answers", size=(FULL, H), aspect="auto", kind="structure",
        alt="In the middle left is 2,2-dimethyloxirane with methanol. The upper arrow, with a base, leads to 1-methoxy-2-methylpropan-2-ol: the partner is on the free carbon atom. The "
            "lower arrow, with an acid, leads to 2-methoxy-2-methylpropan-1-ol: the partner is on the branched carbon atom.")
def two_answers(c):
    page(c, FULL, H)
    d = shape(c, "2-2-dimethyloxirane", 1.7, 3.4, bond=1.0)
    ring(c, d.atom(4), 0.3, IN, 1.4)
    ring(c, d.atom(2), 0.3, OUT, 1.4)
    words(c, 1.7, 1.85, "$+\\ \\mathrm{CH_3OH}$")
    arrow(c, (3.2, 4.1), (5.3, 5.3), IN, 1.2)
    arrow(c, (3.2, 2.7), (5.3, 1.5), OUT, 1.2)
    words(c, 3.9, 5.2, "a base", IN)
    words(c, 3.9, 1.6, "an acid", OUT)
    shape(c, "1-methoxy-2-methylpropan-2-ol", 7.2, 5.4, bond=0.78, highlight=(1, 2, 3))
    shape(c, "2-methoxy-2-methylpropan-1-ol", 7.2, 1.45, bond=0.78, highlight=(1, 2, 3))
    lines(c, 9.35, 5.4, ["The base looks for room:", "the free side."], IN, "right")
    lines(c, 9.35, 1.45, ["The acid looks for the", "place of the plus sign."], OUT, "right")

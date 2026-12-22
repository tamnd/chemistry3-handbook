"""F4, Chapter 4, fig:cpx-answer-same. The six drawings of the problem again, with a line from B to B."""

from _f4_complex import page
from _f4_six import AT, TRANS, six
from _f4_tags import COUNT, MARK, STRUT

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f4-04-answer-same-or-other", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="The six octahedra of the problem. In 1, 3 and 5 a band from B to B goes through the metal, with the word trans. In 2, 4 "
            "and 6 the band goes along an edge and misses the metal, with the word cis.")
def answer_same_or_other(c):
    page(c, FULL, 3.0)

    def band(k, p, q):
        c.segment(p, q, color=MARK if TRANS[k] else COUNT, width=7.0, opacity=0.35)

    six(c, band)
    for k, (x, y) in enumerate(AT):
        c.text((x + 1.45, y - 1.45), rf"{STRUT}\textit{{{'trans' if TRANS[k] else 'cis'}}}", color=MARK if TRANS[k] else COUNT)

"""B2, Chapter 9: where each n comes from."""

from _b2_09 import GREY, INK, NITROGEN, OXYGEN, SECOND, ball, lines, page, phosphate, words
from _b2_ideas import box, link
from chb.figlib import FULL, figure


@figure("b2-09-where-each-n-comes-from", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Two roads from glutamate to urea. The upper road goes from glutamate to free ammonium and to carbamoyl phosphate. The "
            "lower road goes from glutamate to aspartate and to argininosuccinate. Both end in the two nitrogen atoms of urea. The "
            "first one has a blue-green ball, the second one a brown ball.")
def where_each_n_comes_from(c):
    page(c, FULL, 2.3)
    g = box(c, 1.45, 2.9, 2.3, 0.9, ["glutamate,", "the collector"])
    a = box(c, 5.0, 4.6, 2.7, 0.8, "free ammonium", OXYGEN)
    b = box(c, 9.0, 4.6, 3.6, 0.8, "carbamoyl phosphate", NITROGEN)
    d = box(c, 5.0, 1.2, 2.1, 0.8, "aspartate", SECOND)
    e = box(c, 9.0, 1.2, 3.3, 0.8, "argininosuccinate", SECOND)
    for p, q in ((g, a), (g, d)):
        link(c, p, q)
    link(c, a, b)
    link(c, d, e)
    u = box(c, 12.2, 2.9, 1.8, 0.8, "")
    ball(c, 11.7, 2.9)
    words(c, 12.2, 2.9, "C")
    ball(c, 12.7, 2.9, colour=SECOND)
    link(c, b, u)
    link(c, e, u)
    words(c, 12.2, 2.15, "urea")
    words(c, 3.1, 2.9, "", INK)
    lines(c, 7.0, 3.1, ["one N of each urea was free,", "the other one never was"], GREY)

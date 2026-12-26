"""B2, Chapter 9: ammonia and ammonium."""

from _b2_09 import GREY, NITROGEN, WRONG, Graph, many, page, words
from chb.figlib import FULL, figure


@figure("b2-09-ammonia-and-ammonium", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A curve of the share of NH3 in percent against the pH from 5 to 12. It lies near zero up to pH 7, rises, passes 50 "
            "percent at pH 9.24, and is near 100 percent at pH 12. At pH 7.4 a dashed line marks 1.4 percent.")
def ammonia_and_ammonium(c):
    page(c, FULL, 2.6)
    f = lambda x: 100 / (1 + 10 ** (9.2449 - x))
    q = Graph(c, (5, 12), (0, 100), (1.6, 1.35, 10.9, 4.4), [*range(5, 13)], [0, 25, 50, 75, 100], "pH", "share of NH₃ in percent")
    c.curve([q(x, y) for x, y in many(f, 5, 12)], color=NITROGEN, width=2.0)
    c.segment(q(7.4, 0), q(7.4, 45), color=WRONG, width=1.1, dash="dashed")
    c.circle(q(7.4, f(7.4)), 0.09, fill=WRONG, color=WRONG)
    words(c, q(7.4, 0)[0], q(7.4, 53)[1], "pH 7.4 has 1.4 %", WRONG)
    c.circle(q(9.2449, 50), 0.09, fill=NITROGEN, color=NITROGEN)
    words(c, q(9.45, 0)[0], q(9, 46)[1], "half and half at pH 9.24", NITROGEN, "right")
    words(c, q(5.1, 0)[0], q(9, 18)[1], r"nearly all is $\mathrm{NH_4^+}$", GREY, "right")

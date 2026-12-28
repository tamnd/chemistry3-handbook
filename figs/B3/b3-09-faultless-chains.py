"""B3, Chapter 9, fig:rbs-faultless. The share of chains without a fault against the length, for three rates of errors."""

from _b3 import EDGE, note, page
from _b3_01 import plot, words
from chb.figlib import FULL, figure


@figure("b3-09-faultless-chains", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Three falling curves against the number of amino acids from 0 to 1000. One error in 10,000: 99 percent at 110, 97 at 300 and 90 at 1000. One in 1000: 90, 74 and 37. One in 100: 33, 5 and nearly 0.")
def faultless(c):
    page(c, FULL, 3.1)
    at = plot(c, 1.5, 1.4, 9.0, 5.4, (0, 1000), (0, 100), range(0, 1001, 200), (0, 25, 50, 75, 100), "amino acids in the chain", "chains without a fault in \\%")
    for n in (110, 300):
        c.segment(at(n, 0), at(n, 100), color=EDGE, width=0.9, dash="dashed")
    words(c, *at(118, 62), "110", "right")
    words(c, *at(308, 40), "300", "right")
    for f, ink, name in ((1e-4, "#15803D", "1 in 10,000"), (1e-3, "#1D4ED8", "1 in 1000"), (1e-2, "#BE123C", "1 in 100")):
        c.path([at(n, 100 * (1 - f) ** n) for n in range(0, 1001, 10)], color=ink, width=2.4)
        for n in (110, 300):
            c.circle(at(n, 100 * (1 - f) ** n), 0.1, fill=ink, color="white", width=0.7)
        p = at(1000, max(100 * (1 - f) ** 1000, 3))
        words(c, p[0] + 0.15, p[1], name, "right", ink)
    note(c, 13.3, 7.5, "computed")

"""T6, Chapter 7, section 3, check question. Two records: which one is complete?"""

from _t6 import REAL, curve, page, plot, says, words
from _t6_07 import FULL, figure, tanks_e

H = 2.5


@figure("t6-07-check-is-it-all-there", size=(FULL, H), kind="graph",
        alt="Two records of 20 minutes. P climbs to its top at 4 minutes and is back at the line of clear water at the end. Q climbs to its top at 8 minutes and still has more than half of its height when the record ends at 20 minutes.")
def way(c):
    page(c, FULL, H)
    for x, name, n, tau in ((0.9, "P", 3, 6.0), (7.7, "Q", 2, 16.0)):
        at = plot(c, (x, 1.4, x + 4.9, 5.0), (0, 21), (0, 1.1), (0, 5, 10, 15, 20), (), "minutes", "$c$")
        top = max(tanks_e(n, i / 100) for i in range(1, 200))
        curve(c, at, lambda t, n=n, tau=tau, top=top: tanks_e(n, t / tau) / top, 0, 20, colour=REAL, width=2.2)
        words(c, x + 4.4, 4.9, name)
    says(c, 13.3, 0.3, "invented")

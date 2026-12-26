"""B1, Chapter 10, fig:swe-link-name. Maltose with the numbers of both rings and its link in colour."""

from _b1 import page
from _b1_10 import ALPHA, CENTRE, disc, pair, say
from chb.figlib import FULL, figure

H = 2.05


@figure("b1-10-link-with-its-name", size=(FULL, H), kind="structure",
        alt="Two flat glucose rings with the numbers 1 to 6. An oxygen atom below them, in brown, joins carbon 1 of the left ring and carbon 4 of the right ring. Both bonds of the link point down. Below the rings: the left one gives its carbon 1, the link is down, so it is alpha-1,4, and the right one takes it at carbon 4.")
def f(c):
    page(c, FULL, H)
    _, b, o = pair(c, 4.35, 3.1, "maltose", size=1.12, gap=1.25, ink=ALPHA, numbers=True)
    disc(c, b[4], ALPHA)
    say(c, 3.35, 0.75, "gives its carbon 1", CENTRE)
    say(c, o[0], 1.3, "down:", ALPHA)
    say(c, o[0], 0.75, r"$\alpha$-1,4", ALPHA)
    say(c, 10.0, 0.75, "takes it at carbon 4", ALPHA)

"""O2, Chapter 10, fig:dir-agree. Three rings where the wishes of both guests fall on the same places."""

from _o2 import page
from _o2_10 import CENTRE, OUT, Ring, say

from chb.figlib import FULL, figure

H = 2.4
RINGS = (("CH3", 4, "CO2CH3", {2: 2, 6: 2}, "methyl 4-methylbenzoate"), ("CH3", 4, "SO3H", {2: 2, 6: 2}, "4-methylbenzenesulfonic acid"), ("CH3", 3, "CH3", {2: 2, 4: 2, 6: 2}, r"\textit{m}-xylene"))


@figure("o2-10-two-guests-agree", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three rings with two guests each and marks at the free places. With CH3 and CO2CH3 opposite each other, the two places beside CH3 have a green and a brown mark. The same with CH3 and SO3H. In m-xylene the three places beside or opposite the CH3 groups have both marks and the last place has none.")
def agree(c):
    page(c, FULL, H)
    for i, (one, where, two, places, words) in enumerate(RINGS):
        x = 2.2 + 4.55 * i
        r = Ring(c, x, 3.25, 0.8)
        r.guest(1, one, CENTRE, 0.85)
        r.guest(where, two, OUT, 0.85)
        for k in places:
            p = r.out(k, 0.5)
            side = 0.17
            c.circle(p + (-side, 0), 0.15, color=CENTRE, width=1.0, fill=CENTRE)
            c.polygon([p + (side - 0.14, -0.14), p + (side + 0.14, -0.14), p + (side + 0.14, 0.14), p + (side - 0.14, 0.14)], color=OUT, width=1.0, fill=OUT)
        say(c, x, 0.75, words)
    c.circle((3.5, 0.25), 0.12, color=None, fill=CENTRE)
    say(c, 3.75, 0.25, "wish of the green guest", pos="right")
    c.polygon([(7.7, 0.13), (7.94, 0.13), (7.94, 0.37), (7.7, 0.37)], color=None, fill=OUT)
    say(c, 8.1, 0.25, "wish of the brown guest", pos="right")

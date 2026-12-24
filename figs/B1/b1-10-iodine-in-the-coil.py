"""B1, Chapter 10, fig:swe-iodine. Three turns of the coil, cut open, with iodine atoms 3.1 Å apart in the tunnel."""

from _b1 import page
from _b1_10 import ALPHA, GREY, IODINE, chain_in_space, ruler, say, sticks, view
from chb.figlib import FULL, figure

H, S, N, GAP = 2.75, 0.36, 18, 3.1
RADIUS = 1.98                                              # the size of an iodine atom with its electron cloud (van der Waals), in Å
TURNS = N * 8 / 6 / 8


@figure("b1-10-iodine-in-the-coil", size=(FULL, H), kind="molecule-3d",
        alt="The back half of a coil of glucose units lying on its side, three turns long, as sticks. In front of it, in the middle, a row of eight dark blue balls runs from left to right. Neighbours overlap a little. An arrow over one turn says 8 ångström, and an arrow between two balls says 3.1 ångström.")
def f(c):
    page(c, FULL, H)
    o = (6.73, 3.65)
    at = view(S, o, 90)
    chain = chain_in_space("alpha", N)
    back = [(k, a, p) for k, a, p in chain if at(p)[2] < 0.9]
    sticks(c, back, at, r=0.075, width=1.3, link=ALPHA)
    n = 8
    xs = [o[0] + S * GAP * (k - (n - 1) / 2) for k in range(n)]
    for x in xs:
        c.circle((x, o[1]), S * RADIUS, color="#8E98C9", width=0.7, fill=IODINE)
    c.path([(xs[3], o[1]), (xs[4], o[1])], color="white", width=1.2, arrow="<->")
    say(c, (xs[3] + xs[4]) / 2, o[1] + 0.3, "3.1 Å", "white")
    a = o[0] - S * 4
    c.path([(a, 6.35), (a + S * 8, 6.35)], color=ALPHA, width=1.0, arrow="<->")
    say(c, o[0], 6.65, "one turn: 8 Å", ALPHA)
    say(c, 0.2, 0.45, "36 million times larger", GREY, "right")
    say(c, 6.73, 0.45, "iodine", IODINE)
    ruler(c, 10.9, 0.45, S, 5, "5 Å")

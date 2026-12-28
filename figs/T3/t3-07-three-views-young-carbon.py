"""T3, Chapter 7, fig:cgr-three-views-young-carbon. Seen, drawn, written: a cane, a chain with one marked atom, a number."""

from _t3 import MARK, page, tint, words
from _t3_07 import YOUNG, atom, bottle, cane, ground

from chb.figlib import FULL, figure


@figure("t3-07-three-views-young-carbon", size=(FULL, 3.1), kind="three-views",
        alt="Three panels. Seen: a stalk of cane and a bottle. Drawn: a chain of twelve carbon atoms, one of them marked as "
            "carbon-14. Written: the share of young carbon f is 1.00, for the bottle from oil it is 0.")
def views(c):
    page(c, FULL, 3.1)
    for x, t in ((2.2, "seen"), (6.75, "drawn"), (11.25, "written")):
        words(c, x, 7.35, t, colour="mutedtext")
    for x in (4.35, 9.15):
        c.segment((x, 0.6), (x, 7.4), color="light", width=0.8)
    ground(c, 0.5, 2.3, 1.6)
    cane(c, 1.0, 1.6, 5.0, seed=3)
    cane(c, 1.6, 1.6, 4.4, seed=5)
    bottle(c, 3.2, 1.6, 3.4)
    words(c, 2.2, 0.9, "a plant and a bottle")
    pts = [(4.85 + 0.35 * i, 4.2 + (0.2 if i % 2 else -0.2)) for i in range(12)]
    c.path(pts, color="ink", width=1.2)
    for i, p in enumerate(pts):
        c.circle(p, 0.13 if i != 7 else 0.17, fill=tint(YOUNG, 0.5) if i != 7 else YOUNG, color=YOUNG, width=0.8, layer=MARK)
    c.segment((pts[7][0], pts[7][1] + 0.2), (pts[7][0], 5.35), color=YOUNG, width=0.8)
    words(c, 6.9, 5.65, "carbon-14", colour=YOUNG)
    words(c, 6.75, 0.9, "one atom marked")
    words(c, 11.25, 4.9, "$f = 1.00$")
    words(c, 11.25, 4.4, "from cane")
    words(c, 11.25, 3.3, "$f = 0$")
    words(c, 11.25, 2.8, "from oil")
    words(c, 11.25, 0.9, "the share of young")
    words(c, 11.25, 0.5, "carbon")

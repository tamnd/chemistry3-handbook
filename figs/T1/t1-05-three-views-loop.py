"""T1, Chapter 5, the opening. A pipe that turns back, in three views: the plant, the gas inside, the account of the mixing point."""

from _t1 import ROUND, page, tint, words
from _t1_02 import METAL, card
from _t1_05 import A, H as H2, N, S, joint

from chb.figlib import FULL, FILL, figure
from chb.figlib import particles as pt

H = 2.6


@figure("t1-05-three-views-loop", size=(FULL, H), kind="three-views",
        alt="Three panels. What you see: a thick pipe that leaves a vessel at its top, bends and comes back to the pipe at its foot. What goes round: inside a piece of this pipe molecules of nitrogen and hydrogen, with one atom of argon among them, all of them on the way back. What the account says, in moles: 100 fresh and 390 back are 490 into the reactor.")
def way(c):
    page(c, FULL, H)
    for x0, x1, t in ((0.15, 4.35, "What you see"), (4.6, 8.8, "What goes round"), (9.05, 13.3, "What the account says")):
        card(c, x0, 0.15, x1, 5.75)
        words(c, (x0 + x1) / 2, 6.2, t)
    # the vessel with its pipe
    def tube(points, r=0.16):
        for w, ink in ((2 * r / 0.0353, "ink"), (2 * r / 0.0353 - 2.4, tint(METAL, 0.45))):
            c.path(points, color=ink, width=w, layer=FILL)
    tube([(3.1, 4.6), (3.1, 5.2), (1.1, 5.2), (1.1, 1.15)])
    tube([(0.35, 1.15), (3.1, 1.15)])
    c.rounded_rect(2.55, 0.95, 3.65, 4.6, 0.3, width=1.3, fill=tint(METAL, 0.6), layer=1)
    for y in (1.75, 2.75, 3.75):
        c.segment((2.55, y), (3.65, y), color="muted", width=0.8)
    words(c, 1.95, 0.5, "one pipe turns back")
    # inside the pipe
    for y in (1.5, 4.7):
        c.segment((4.75, y), (8.65, y), width=2.4, color=METAL)
    for x, y, s, a in ((5.3, 2.2, N, 20), (6.4, 4.1, N, 80), (5.4, 3.9, H2, 40), (6.1, 3.1, H2, 100), (7.0, 2.1, H2, 10), (7.3, 3.4, H2, 60), (8.2, 4.2, H2, 150),
                       (8.2, 2.3, H2, 80), (7.15, 4.2, H2, 0), (5.2, 3.1, H2, 170), (6.2, 1.95, H2, 130)):
        pt.molecule(c, (x, y), s, r=0.24, turn=a)
    pt.molecule(c, (8.0, 3.2), A, r=0.24, show="symbol")
    words(c, 7.62, 2.83, "argon", colour="mutedtext")
    c.arrow((7.6, 5.1), (5.8, 5.1), color=ROUND, width=1.8)
    words(c, 6.7, 1.05, "nitrogen and hydrogen, 1 to 3", colour="mutedtext")
    pt.not_to_scale(c, (6.7, 0.52))
    # the account
    for y, name, n in ((4.9, "fresh gas", 1), (4.1, "comes back", 7), (2.9, "into the reactor", 2)):
        words(c, 9.35, y, name, pos="right")
        words(c, 13.0, y, f"{S.total(n):.0f}", pos="left")
    c.segment((9.35, 3.5), (13.0, 3.5), color="muted", width=0.8)
    joint(c, 11.2, 1.7)
    c.arrow((9.7, 1.7), (11.0, 1.7), width=1.3)
    c.arrow((11.4, 1.7), (12.8, 1.7), width=1.3)
    c.arrow((11.2, 2.45), (11.2, 1.9), width=1.3, color=ROUND)
    words(c, 11.2, 0.95, "where two streams meet,", colour="mutedtext")
    words(c, 11.2, 0.55, "in mol", colour="mutedtext")

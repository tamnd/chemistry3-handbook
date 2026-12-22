"""P2, Chapter 12, fig:cor-opening. A drop of salt water on iron, from above: at the start and some hours later."""

from _p2_12 import IRON, RUST, WATER, disc, ring

from chb.figlib import BACK, FULL, figure, tint

COLOURS = "real"   # dark mode of the site keeps them


def sheet(c, x):
    c.path([(x - 2.6, -2.35), (x + 2.6, -2.35), (x + 2.6, 2.35), (x - 2.6, 2.35)], closed=True, width=0.6,
           fill=tint(IRON, 0.55), layer=BACK)


@figure("p2-12-opening", size=(FULL, 2.75), kind="drawing",
        alt="Two pictures of a round drop on a grey sheet of iron, seen from above. At the start the drop is clear. Some "
            "hours later a brown ring of rust lies inside the drop. The rim of the drop is still bright, and in the "
            "middle the iron is dark and has a pit, with no rust on it.")
def opening(c):
    for x, words in ((0, "at the start"), (6.6, "some hours later")):
        sheet(c, x)
        c.text((x, 2.7), words)
    disc(c, (0, 0), 1.9, WATER, 0.55)
    c.circle((0, 0), 1.9, color=WATER, width=1.2)
    disc(c, (6.6, 0), 1.9, WATER, 0.6)
    ring(c, (6.6, 0), 0.95, 1.6, RUST, n=520, size=(0.05, 0.12))
    disc(c, (6.6, 0), 0.62, IRON, 0.12)
    c.circle((6.6, 0), 1.9, color=WATER, width=1.2)
    X = 9.75
    for y, words, p in ((1.5, "rim: still bright", (7.96, 1.22)), (0.35, "ring of rust", (7.9, 0.2)),
                        (-0.8, "middle: a pit, no rust", (6.95, -0.2))):
        c.text((X, y), words, pos="right", gap=0)
        c.segment((X - 0.1, y), p, color="ink", width=0.6)
    c.segment((X, -2.1), (X + 1.9, -2.1), width=1.0)
    for x in (X, X + 1.9):
        c.segment((x, -2.2), (x, -2.0), width=1.0)
    c.text((X + 0.95, -1.75), "about 4 mm")

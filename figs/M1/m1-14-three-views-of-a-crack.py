"""M1, Chapter 14: a crack as a line, as chains that end, and as one broken bond."""

from _m1_14 import ONE, WRONG, dot, page, panel, scissors, tint, words, worm

from chb.figlib import FULL, figure

H = 2.35


@figure("m1-14-three-views-of-a-crack", size=(FULL, H), aspect="auto", kind="three-views",
        alt="Three panels. What you see: a pale surface with a dark crack line. What the particles do: wavy chains cross the gap in the "
             "inside, and at the crack they end on both sides. How we write it: a zigzag chain with one bond cut in two.")
def three_views(c):
    page(c, FULL, H)
    for k, t in enumerate(("what you see", "what the chains do", "how we write it")):
        x = 0.2 + 4.45 * k
        panel(c, x, 0.65, x + 4.15, 5.05, k=0.97)
        words(c, x + 2.07, 5.45, t)
    c.polygon([(0.5, 1.0), (4.05, 1.0), (4.05, 4.7), (0.5, 4.7)], fill=tint(ONE, 0.82), color=None)
    c.path([(2.0, 4.7), (2.2, 4.1), (1.95, 3.5), (2.35, 2.9), (2.15, 2.3), (2.45, 1.8)], color="ink", width=2.2)
    c.path([(1.95, 3.5), (1.5, 3.2), (1.25, 2.75)], color="ink", width=1.2)
    for j in range(8):
        y = 1.1 + 0.48 * j
        if j < 2:
            worm(c, 4.85, 8.6, y, seed=j + 3)
        else:
            gap = 0.1 + 0.1 * (j - 1)
            worm(c, 4.85, 6.75 - gap, y, seed=j + 3)
            worm(c, 6.75 + gap, 8.6, y, seed=j + 30)
            for x in (6.75 - gap, 6.75 + gap):
                dot(c, (x, y), colour=WRONG, r=0.05)
    pts = [(9.55 + 0.42 * j, 2.75 + (0.24 if j % 2 else 0)) for j in range(9)]
    c.path(pts[:5], color="ink", width=1.3)
    c.path([(a + 0.1, b) for a, b in pts[5:]], color="ink", width=1.3)
    c.segment(pts[4], (pts[5][0] + 0.1, pts[5][1]), color=WRONG, width=1.1, dash="dotted")
    scissors(c, 11.49, 2.87, 0.42)
    words(c, 11.17, 1.7, "one bond", WRONG)
    words(c, 6.72, 0.25, "from the surface of the peg to one bond", "mutedtext")

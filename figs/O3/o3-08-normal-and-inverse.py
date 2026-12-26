"""O3, Chapter 8, fig:kie-normal-inverse. The gap that shrinks up to the pass and the gap that grows."""

from _o3_08 import FULL, HEAVY, LIGHT, figure, floor, frame, page, road, say
def half(c, x, title, first, top, words):
    frame(c, x, 0.2, x + 6.5, 6.0)
    say(c, x + 3.25, 6.35, title)
    road(c, [(x + 1.5, 1.0), (x + 4.6, 3.6)], x0=x + 0.75, x1=x + 5.85)
    for px, y, gap, side in ((x + 1.5, 1.35, first, -1), (x + 4.6, 3.95, top, 1)):
        floor(c, px, y + gap, 0.62, LIGHT, "H", side, gap=3)
        floor(c, px, y, 0.62, HEAVY, "D", side, gap=3)
    c.segment((x + 1.0, 3.95 + top), (x + 3.98, 3.95 + top), color=LIGHT, width=0.7, dash="dotted")
    c.segment((x + 1.0, 3.95), (x + 3.98, 3.95), color=HEAVY, width=0.7, dash="dotted")
    c.arrow((x + 1.2, 1.35 + first), (x + 1.2, 3.95 + top), color=LIGHT, width=1.1)
    c.arrow((x + 1.75, 1.35), (x + 1.75, 3.95), color=HEAVY, width=1.1)
    say(c, x + 4.6, 5.55, words)


@figure("o3-08-normal-and-inverse", size=(FULL, 2.65), aspect="auto", kind="energy-profile",
        alt="Two ways up to a pass. On the left the gap between the floors of H and D is large at the start and small on the pass, so H has the "
            "shorter climb. On the right the gap is small at the start and large on the pass, so D has the shorter climb.")
def normal_inverse(c):
    page(c, FULL, 2.65)
    half(c, 0.1, "it opens: the gap shrinks", 1.0, 0.45, "H is faster")
    half(c, 6.85, "it closes: the gap grows", 0.45, 1.0, "D is faster")

"""A2, Chapter 9, fig:exh-who-swaps. The way of one hydrogen through a box with one ethanol and seven molecules of heavy water."""

from _a2_09 import FULL, GREY, STRUT, WRONG, ball, balls, figure, frame, math, page

PLACES = ((1.1, 4.75, 10), (3.3, 4.85, -20), (5.6, 4.6, 35), (6.4, 2.8, -10), (1.1, 0.95, -15), (3.4, 0.85, 25), (5.7, 1.0, 0))
WAY = ((3.4, 3.4), (6.0, 2.45), (5.15, 4.35), (3.65, 4.6))


def hop(c, p, q, word, lift=0.18):
    """A curved arrow from p to q that stops before both, with a number."""
    d = math.dist(p, q)
    n = (-(q[1] - p[1]) / d, (q[0] - p[0]) / d)
    pts = [(p[0] + t * (q[0] - p[0]) + 4 * lift * t * (1 - t) * n[0], p[1] + t * (q[1] - p[1]) + 4 * lift * t * (1 - t) * n[1])
           for t in [0.36 / d + k / 20 * (1 - 0.72 / d) for k in range(21)]]
    c.path(pts, color=WRONG, width=1.3, arrow="->")
    c.text((pts[10][0] + 0.25 * n[0], pts[10][1] + 0.25 * n[1]), STRUT + word, color=WRONG)


@figure("a2-09-who-swaps", size=(FULL, 2.45), aspect="auto", kind="particles",
        alt="A box with one ethanol and seven molecules of water. Three numbered arrows show the way of one H: from the oxygen atom of the ethanol to a first "
            "molecule of water, then to a second one, then to a third one. The ethanol now has a D on oxygen, and all its other H are where they were.")
def who_swaps(c):
    page(c, FULL, 2.45)
    frame(c, 0.1, 0.1, 7.6, 5.6, "after three swaps")
    balls(c, "ethanol", 2.0, 2.85, last="D")
    ends = []
    for i, (x, y, turn) in enumerate(PLACES):
        ends.append(balls(c, "water", x, y, turn=turn, both=("D", "H") if i == 1 else ("D", "D"), ring=WRONG))
    start = (2.0 + 0.6 * 1.72, 2.85 + 0.6 * 0.6)
    for k, (p, q) in enumerate(((start, ends[3][0]), (ends[3][0], ends[2][0]), (ends[2][0], ends[1][1])), 1):
        hop(c, p, q, str(k), lift=(0.18, -0.25, 0.12)[k - 1])
    ball(c, 8.4, 4.75, "H")
    c.text((8.85, 4.75), STRUT + "H: the instrument hears it", pos="right", gap=0)
    ball(c, 8.4, 3.95, "D")
    c.text((8.85, 3.95), STRUT + "D: silent", pos="right", gap=0)
    for k, words in enumerate(("The five H on carbon stay.", "The H on oxygen has left", "for the water, and it", "goes on from there.")):
        c.text((8.15, 2.9 - 0.5 * k), STRUT + words, color="ink" if k else GREY, pos="right", gap=0)

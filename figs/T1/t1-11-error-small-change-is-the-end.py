"""T1, Chapter 11, wrong idea 2. A flat piece of the argon's curve looks like the end (crossed out); the piece on its curve."""

from _t1 import page, tint, words
from _t1_02 import card, cross
from _t1_11 import ARGON, END, RED, rounds

from chb.figlib import FULL, figure

H = 2.9
A = [v[1] for v in rounds(200)]
assert round(A[100], 1) == 35.9 and round(A[100] - A[99], 2) == 0.08 and round(END[1] - A[100], 1) == 3.1


@figure("t1-11-error-small-change-is-the-end", size=(FULL, H), kind="story",
        alt="Left, crossed out: the piece of the curve from round 95 to round 100, looking flat, with the words it stands still. Right: the whole curve of the argon over 200 rounds. The same piece is marked at round 100, at 35.9 mol, and an arrow shows that 3.1 mol are missing up to the dashed line at 39 mol.")
def way(c):
    page(c, FULL, H)
    card(c, 0.1, 0.15, 5.2, 7.2, "it stands still?")
    card(c, 5.4, 0.15, 13.36, 7.2, "the same piece on the whole curve")
    x0, y0, w, h = 0.95, 1.4, 3.7, 4.6
    c.path([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], closed=True, color="muted", width=0.9, fill=tint(RED, 0.92))
    pts = [(x0 + w * (n - 95) / 5, y0 + h * (0.5 + (A[n] - A[100]) / 8)) for n in range(95, 101)]
    c.path(pts, color=ARGON, width=2.2)
    for p in pts:
        c.circle(p, 0.07, color=ARGON, fill=ARGON)
    words(c, x0 + w / 2, y0 + h - 0.65, ["the last step:", "0.08 mol"], colour=RED)
    words(c, x0 + w / 2, 0.85, "rounds 95 to 100", colour="mutedtext")
    cross(c, x0 + 0.2, y0 + 0.2, x0 + w - 0.2, y0 + h - 0.2)

    def at(n, v):
        return 6.4 + 6.2 * n / 200, 1.4 + 4.6 * v / 42

    c.path([at(0, 0), (12.95, 1.4)], width=1.0, arrow="->")
    c.path([at(0, 0), (6.4, 6.4)], width=1.0, arrow="->")
    for n in (0, 100, 200):
        words(c, at(n, 0)[0], 1.08, str(n))
    words(c, at(150, 0)[0], 0.75, "round", colour="mutedtext")
    words(c, 6.3, at(0, 39)[1], "39", pos="left", gap=0)
    c.segment(at(0, 39), at(200, 39), color="muted", width=1.0, dash="dashed")
    c.path([at(n, v) for n, v in enumerate(A)], color=ARGON, width=2.0)
    p, q = at(92, 32.5), at(103, 39)
    c.path([p, (q[0], p[1]), q, (p[0], q[1])], closed=True, color=RED, width=1.1)
    words(c, *at(107, 28.5), ["35.9 mol after", "100 rounds: 3.1", "are still missing"], pos="right", gap=0, colour=RED)

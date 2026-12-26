"""T1, Chapter 11, summary. The way through a whole flow sheet in six steps."""

from _t1 import arrow, page, words
from _t1_02 import card
from _t1_05 import curve
from _t1_11 import ARGON, KEEP, NH3, REACT, RED, ROUND, badge, block, ring, scissors

from chb.figlib import FULL, figure

H = 3.6


@figure("t1-11-summary-whole-sheet", size=(FULL, H), kind="drawing",
        alt="Six panels. 1 order: a row of boxes with a band round two of them that hang together. 2 cut: a ring of boxes with scissors. 3 guess: an empty slip with a question mark at the cut. 4 round: a staircase between two lines. 5 stop: what is left is s over 1 minus s times the last change. 6 test: a line round the whole plant, what comes in must go out.")
def way(c):
    page(c, FULL, H)
    w, h = 4.3, 4.2
    at = [(0.1 + 4.48 * k, 4.75) for k in range(3)] + [(0.1 + 4.48 * k, 0.15) for k in range(3)]
    for k, ((x, y), t) in enumerate(zip(at, ("order", "cut", "guess", "go round", "stop", "test")), 1):
        card(c, x, y, x + w, y + h)
        badge(c, x + 0.45, y + h - 0.42, k, RED if k == 2 else ROUND if k == 4 else REACT)
        words(c, x + 0.9, y + h - 0.42, t, pos="right", gap=0)
    # 1
    x, y = at[0]
    c.rounded_rect(x + 1.32, y + 1.1, x + 3.03, y + 2.8, 0.25, color=ROUND, width=1.2, dash="dashed")
    xs = [x + v for v in (0.65, 1.75, 2.6, 3.7)]
    for v in xs:
        block(c, v, y + 1.65, "", 0.5, 0.5)
    for p, q in zip(xs, xs[1:]):
        arrow(c, [(p + 0.25, y + 1.65), (q - 0.25, y + 1.65)], width=0.9)
    arrow(c, [(xs[2], y + 1.9), (xs[2], y + 2.4), (xs[1], y + 2.4), (xs[1], y + 1.9)], "round", width=0.9)
    words(c, x + 2.15, y + 0.5, "solve what is ready", colour="mutedtext")
    # 2
    x, y = at[1]
    ring(c, x + 2.15, y + 1.95, ("", "", "", ""), rx=0.9, ry=0.65, w=0.5, h=0.5)
    scissors(c, x + 1.25, y + 1.95, 0, 0.8)
    words(c, x + 2.15, y + 0.5, "few numbers, few cuts", colour="mutedtext")
    # 3
    x, y = at[2]
    c.path([(x + 1.25, y + 1.2), (x + 3.05, y + 1.2), (x + 3.05, y + 2.8), (x + 1.25, y + 2.8)], closed=True, color=REACT, width=1.1, fill="white")
    words(c, x + 2.15, y + 2.4, "0 mol?")
    words(c, x + 2.15, y + 2.0, "380 mol?")
    words(c, x + 2.15, y + 1.6, "900 mol?")
    words(c, x + 2.15, y + 0.5, "any start will do", colour="mutedtext")
    # 4
    x, y = at[3]
    s = 2.4

    def pt(u, v):
        return x + 0.75 + 1.18 * s * u, y + 0.95 + s * v

    c.path([pt(0, 0), pt(1.05, 0)], width=0.8)
    c.path([pt(0, 0), pt(0, 1.05)], width=0.8)
    c.path([pt(0, 0), pt(1, 1)], color="muted", width=1.2)
    curve(c, pt, lambda u: 0.3 + 0.66 * u, 0, 1, n=2, colour=REACT, width=1.4)
    u, pts = 0.0, [pt(0, 0)]
    for _ in range(5):
        v = 0.3 + 0.66 * u
        pts += [pt(u, v), pt(v, v)]
        u = v
    c.path(pts, color=ROUND, width=1.2)
    words(c, x + 2.15, y + 0.5, "what comes back is next", colour="mutedtext")
    # 5
    x, y = at[4]
    words(c, x + 2.15, y + 2.75, "the error that is left:", colour=ARGON)
    c.text((x + 2.15, y + 1.8), r"$\dfrac{s}{1-s}\;d$")
    words(c, x + 2.15, y + 0.5, f"{KEEP[1] / (1 - KEEP[1]):.0f} times d for the argon", colour="mutedtext")
    # 6
    x, y = at[5]
    c.rounded_rect(x + 1.05, y + 1.2, x + 3.25, y + 2.95, 0.3, color=RED, width=1.4, dash="dotted")
    for v in (1.65, 2.65):
        block(c, x + v, y + 1.8, "", 0.45, 0.45)
    arrow(c, [(x + 1.88, y + 1.8), (x + 2.42, y + 1.8)], width=0.9)
    arrow(c, [(x + 2.65, y + 2.03), (x + 2.65, y + 2.5), (x + 1.65, y + 2.5), (x + 1.65, y + 2.03)], "round", width=0.9)
    arrow(c, [(x + 0.4, y + 1.8), (x + 1.42, y + 1.8)], width=0.9)
    arrow(c, [(x + 2.88, y + 1.8), (x + 3.95, y + 1.8)], width=0.9, colour=NH3)
    words(c, x + 2.15, y + 0.5, "what comes in goes out", colour="mutedtext")

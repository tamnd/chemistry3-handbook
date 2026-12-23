"""O2, Chapter 3, fig:imi-cards. The slips of the lab on paper. A tick at an edge is a hand: a bond that must join another one."""

from _o2_03 import FULL, card, ce, figure, page, words

H = 2.6


def slip(c, x, y, w, text, hands):
    """A slip with its hands: r, l, t and b are the edges, and a letter twice is two hands at one edge."""
    h = 0.95
    card(c, x, y, x + w, y + h, "ink", "white", 1.0, 0.05)
    words(c, x + w / 2, y + h / 2, text)
    for s in set(hands):
        n = hands.count(s)
        for k in range(n):
            u = (k + 1) / (n + 1)
            px, py = {"r": (x + w, y + u * h), "l": (x, y + u * h), "t": (x + u * w, y + h), "b": (x + u * w, y)}[s]
            dx, dy = {"r": (0.25, 0), "l": (-0.25, 0), "t": (0, 0.25), "b": (0, -0.25)}[s]
            c.segment((px, py), (px + dx, py + dy), color="accent", width=2.0)


@figure("o2-03-cards-with-nitrogen", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Slips of paper. First set: CH3-CH with two ticks, O with two ticks, CH3CH2CH2-N with two ticks, and two slips H with one tick each. Second "
            "set: CH3-C-CH3 with two ticks, and a ring piece of morpholine with N and one tick.")
def slips(c):
    page(c, FULL, H)
    words(c, 0.4, 6.15, "for steps 1 to 5", "muted", "right")
    slip(c, 0.4, 4.65, 2.3, ce("CH3-CH"), "rr")
    slip(c, 3.7, 4.65, 0.95, ce("O"), "ll")
    slip(c, 5.8, 4.65, 3.4, ce("CH3CH2CH2-N"), "rr")
    slip(c, 10.3, 4.65, 0.95, ce("H"), "l")
    slip(c, 12.1, 4.65, 0.95, ce("H"), "l")
    c.segment((0.4, 3.85), (13.05, 3.85), color="muted", width=0.6, dash="dashed")
    words(c, 0.4, 3.3, "besides these, for steps 6 and 7", "muted", "right")
    slip(c, 0.4, 1.75, 3.2, ce("CH3-C-CH3"), "bb")
    x, y = 6.6, 2.2
    card(c, 5.8, 0.6, 9.2, 2.75, "ink", "white", 1.0, 0.05)
    pts = [(x, y - 1.2), (x, y - 0.35), (x + 0.85, y + 0.1), (x + 1.7, y - 0.35), (x + 1.7, y - 1.2), (x + 0.85, y - 1.45)]
    pts = [(6.75, 1.68), (7.25, 2.3), (8.05, 2.3), (8.5, 1.68), (8.05, 1.05), (7.25, 1.05)]
    for a, b in ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)):
        p, q = pts[a], pts[b]
        u, v = (0.3 if a in (0, 3) else 0.0), (0.7 if b in (0, 3) else 1.0)
        c.segment((p[0] + u * (q[0] - p[0]), p[1] + u * (q[1] - p[1])), (p[0] + v * (q[0] - p[0]), p[1] + v * (q[1] - p[1])), color="ink", width=1.1)
    words(c, *pts[0], ce("O"))
    words(c, *pts[3], ce("N"))
    c.segment((9.2, 1.68), (9.45, 1.68), color="accent", width=2.0)
    words(c, 10.0, 1.68, "a tick is a hand", "accent", "right")

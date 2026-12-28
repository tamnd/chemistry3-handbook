"""I3, Chapter 13: who meets whom. fig:mts-partners, fig:mts-pairs, fig:mts-halves, fig:mts-paper, fig:mts-three-uses, fig:mts-chance-wheel,
fig:mts-two-partners. The drawings are plans and no shapes of molecules."""

import math

from _i3 import CHLORINE, METAL, OTHER, SHORE, bold, page, panel, say
from _i3_halves import HUE, alkene, between, carbene, half, pair
from chb.figlib import FULL, figure, tint

RING = HUE["ring"]


def arc_ring(c, o, r, start=25, stop=335, hue=RING, width=2.2):
    pts = [(o[0] + r * math.cos(math.radians(a)), o[1] + r * math.sin(math.radians(a))) for a in range(start, stop + 1, 5)]
    c.path(pts, color=hue, width=width)
    return pts[0], pts[-1]


def chain(c, x, y, a, b, r=0.32, w=1.5, size="normalsize", words="ring"):
    """A half, the opened ring and a half, with double lines."""
    p, q = (x, y), (x + 2.3 + w - 1.5, y)
    m = (x + (q[0] - x) / 2, y)
    between(c, p, (m[0] - w / 2 + 0.32, y), 2, r)
    between(c, (m[0] + w / 2 - 0.32, y), q, 2, r)
    c.rounded_rect(m[0] - w / 2 + 0.1, y - r, m[0] + w / 2 - 0.1, y + r, 0.12, color=RING, width=1.5, fill=tint(RING, 0.82))
    say(c, *m, words, size=size)
    half(c, p, a, r=r, size=size)
    half(c, q, b, r=r, size=size)
    return q[0]


@figure("i3-13-ring-and-chain", size=(FULL, 2.15), aspect="auto", kind="structure",
        alt="On the left cyclopentene as a ring of five carbon atoms with a double bond. When it opens it is a piece with two equal ends and five carbon atoms. On the right "
            "pent-2-ene as a zigzag chain. Its double bond parts it into the half A with 2 carbon atoms and the half B with 3.")
def partners(c):
    page(c, FULL, 2.15)
    panel(c, 0.1, 0.1, 6.65, 5.36, "the ring: cyclopentene")
    o, r = (1.65, 2.95), 0.95
    pts = [(o[0] + r * math.cos(math.radians(90 + 72 * k + 36)), o[1] + r * math.sin(math.radians(90 + 72 * k + 36))) for k in range(5)]
    low = sorted(range(5), key=lambda k: pts[k][1])
    c.path(pts, color=RING, width=2.2, closed=True)
    a, b = pts[low[0]], pts[low[1]]
    if low[0] and a[0] > b[0]:
        a, b = b, a
    top = min(range(5), key=lambda k: -pts[k][1])
    p, q = pts[top], pts[(top + 1) % 5]
    m = lambda u: (o[0] + 0.8 * (u[0] - o[0]), o[1] + 0.8 * (u[1] - o[1]))
    c.segment(m(p), m(q), color=RING, width=2.2)
    c.arrow((2.85, 2.95), (3.55, 2.95), color=METAL, width=1.6)
    y = 2.95
    for d in (-0.06, 0.06):
        c.segment((3.75, y + d), (4.15, y + d), color=METAL, width=1.8)
        c.segment((5.95, y + d), (6.35, y + d), color=METAL, width=1.8)
    c.rounded_rect(4.15, y - 0.36, 5.95, y + 0.36, 0.12, color=RING, width=1.5, fill=tint(RING, 0.82))
    say(c, 5.05, y, "5 C")
    say(c, 5.05, 1.9, "two equal ends")
    say(c, 3.37, 0.75, "opens to one piece with 5 carbon atoms", color="mutedtext")
    panel(c, 6.85, 0.1, 13.36, 5.36, "the chain: pent-2-ene")
    z = [(8.2, 3.35), (9.0, 3.85), (9.95, 3.4), (10.75, 3.9), (11.7, 3.45)]
    A, B = HUE["A"], HUE["B"]
    c.path(z[:2], color=A, width=2.4)
    c.path(z[2:], color=B, width=2.4)
    mid = ((z[1][0] + z[2][0]) / 2, (z[1][1] + z[2][1]) / 2)
    for s in (0.06, -0.06):
        n = (0.43 * s, 0.9 * s)
        c.segment((z[1][0] + n[0], z[1][1] + n[1]), (mid[0] + n[0], mid[1] + n[1]), color=A, width=2.2)
        c.segment((mid[0] + n[0], mid[1] + n[1]), (z[2][0] + n[0], z[2][1] + n[1]), color=B, width=2.2)
    c.segment((mid[0], 4.6), (mid[0], 2.75), color=OTHER, width=1.2, dash="dashed")
    for p, h in zip(z, (A, A, B, B, B), strict=True):
        c.circle(p, 0.12, fill=h, color=h, width=1)
    alkene(c, (9.95, 1.95), "A", "B", 1.5, r=0.38)
    say(c, 8.7, 1.95, "2 C", pos="left", color=A)
    say(c, 11.2, 1.95, "3 C", pos="right", color=B)
    say(c, 10.1, 0.75, "two different halves", color="mutedtext")


@figure("i3-13-pair-by-pair", size=(FULL, 1.95), aspect="auto", kind="mechanism",
        alt="Three stages of the path pair by pair, which is wrong. Two whole alkenes, A with B and A with B, sit on one metal. Then the four halves form a square. Then it opens the "
            "other way, and A with A and B with B leave. The metal is empty again.")
def pairs(c):
    page(c, FULL, 1.95)
    y = 2.75
    xs = (2.05, 6.73, 11.4)
    for x, words in zip(xs, ("two whole alkenes come", "four halves in a square", "two new alkenes leave"), strict=True):
        say(c, x, 0.45, words)
    d = 0.62
    for k, x in enumerate(xs):
        at = {(-1, 1): "A", (1, 1): "B", (-1, -1): "A", (1, -1): "B"}
        put = {s: (x + d * s[0] * (1.0 if k != 2 else 1.55), y + d * s[1] * (1.45 if k == 0 else 1.0)) for s in at}
        for a, b, n in (((-1, 1), (1, 1), 2 if k == 0 else 1 if k == 1 else 0), ((-1, -1), (1, -1), 2 if k == 0 else 1 if k == 1 else 0),
                        ((-1, 1), (-1, -1), (0, 1, 2)[k]), ((1, 1), (1, -1), (0, 1, 2)[k])):
            if n:
                between(c, put[a], put[b], n)
        for s, name in at.items():
            half(c, put[s], name)
    for x in xs:
        half(c, (x, y), "M", r=0.24 if x == xs[1] else 0.28, size="small")
    for a, b in ((3.45, 5.35), (8.1, 9.65)):
        c.arrow((a, y), (b, y), color=METAL, width=2.0)


@figure("i3-13-half-by-half", size=(FULL, 2.0), aspect="auto", kind="mechanism",
        alt="Three stages of the path half by half. The metal holds the half A. An alkene with B and A comes. The metal keeps the half B, and the alkene that leaves has the old "
            "half A of the metal and the half A of the guest.")
def halves(c):
    page(c, FULL, 2.0)
    y = 2.75
    for x, words in zip((2.3, 6.73, 11.2), ("the metal holds a half", "an alkene comes", "another half stays"), strict=True):
        say(c, x, 0.45, words)
    carbene(c, (2.3, y), "A", 1.3)
    p, q = carbene(c, (6.0, y), "A", 1.3)
    s, t = alkene(c, (7.7, y), "B", "A", 1.3, upright=True)
    for a, b in ((p, s), (q, t)):
        between(c, a, b, 1, dash="dashed", hue=SHORE)
    pair(c, (10.55, y + 0.65), (11.85, y + 0.65), "M", "B")
    pair(c, (10.55, y - 0.65), (11.85, y - 0.65), "A", "A")
    for a, b in ((3.2, 5.1), (8.5, 9.75)):
        c.arrow((a, y), (b, y), color=METAL, width=2.0)
    say(c, 6.73, 4.65, "the two double bonds side by side", size="small", color="mutedtext")
    say(c, 11.2, 4.65, "still not empty", size="small", color="mutedtext")


@figure("i3-13-halves-in-two-bowls", size=(FULL, 2.85), aspect="auto", kind="drawing",
        alt="Above the pieces: a card with A and B, a card with the word ring and two empty ends, and the card M with a half on it. Below left the first rule: the two halves of one "
            "pentene go to the two ends of one ring. Below right the second rule: one end gets the half from M, the other end gets a half of the next pentene, and the last half goes to M.")
def paper(c):
    page(c, FULL, 2.85)

    def card(x, y, a="", hue=METAL, w=0.75, h=0.66):
        c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.03, color=hue, width=1.2, fill=tint(hue, 0.85) if a else "white")
        if a:
            say(c, x, y, a)

    A, B = HUE["A"], HUE["B"]
    y = 6.35
    card(1.0, y, "A", A)
    card(1.75, y, "B", B)
    say(c, 2.3, y, "11 pentenes", pos="right")
    card(5.9, y, "ring", RING, 1.4)
    say(c, 6.75, y, "10 rings", pos="right")
    card(10.0, y, "M", METAL, 0.9)
    say(c, 10.6, y, "1 metal", pos="right")
    panel(c, 0.1, 0.1, 5.7, 5.55, "pair by pair")
    card(2.2, 4.35, "A", A)
    card(2.95, 4.35, "B", B)
    say(c, 3.5, 4.35, "one pentene", pos="right", size="small", color="mutedtext")
    c.arrow((2.15, 3.95), (1.85, 2.75), color=A, width=1.6)
    c.arrow((3.0, 3.95), (3.9, 2.75), color=B, width=1.6)
    card(1.8, 2.3, "A", A)
    card(2.9, 2.3, "ring", RING, 1.4)
    card(4.0, 2.3, "B", B)
    say(c, 2.9, 1.3, "both ends from one pentene")
    say(c, 2.9, 0.65, "then the chains exchange ends", color="mutedtext")
    panel(c, 5.9, 0.1, 13.36, 5.55, "half by half")
    card(7.0, 4.35, "M", METAL, 0.9)
    card(7.85, 4.35, "A", A)
    card(10.35, 4.35, "A", A)
    card(11.1, 4.35, "B", B)
    say(c, 12.05, 3.55, "next pentene", size="small", color="mutedtext")
    c.arrow((7.85, 3.95), (7.85, 2.75), color=A, width=1.6)
    c.arrow((11.05, 3.95), (10.2, 2.75), color=B, width=1.6)
    card(7.85, 2.3, "A", A)
    card(8.95, 2.3, "ring", RING, 1.4)
    card(10.05, 2.3, "B", B)
    c.path([(10.0, 4.78), (9.7, 4.95), (8.7, 4.95)], color=A, width=1.4, dash="dashed")
    c.arrow((8.7, 4.95), (8.25, 4.72), color=A, width=1.4)
    say(c, 9.6, 1.3, "the ends come from two pentenes")
    say(c, 9.6, 0.65, "the half that is left goes onto M", color="mutedtext")


@figure("i3-13-three-uses-one-square", size=(FULL, 2.85), aspect="auto", kind="story",
        alt="Three rows. Two alkenes exchange halves, and ethene leaves as a gas. One molecule with two double bonds closes to a ring, and ethene leaves. A ring with strain opens to a "
            "long chain, and the strain is paid out.")
def uses(c):
    page(c, FULL, 2.85)
    P, Q = HUE["A"], HUE["B"]
    say(c, 2.15, 6.85, bold("before"))
    say(c, 7.05, 6.85, bold("after"))
    say(c, 11.45, 6.85, bold("what pushes"))
    for k, push in enumerate((("ethene leaves,", "or much of one partner"), ("ethene leaves,", "and thin solution"), ("the strain", "of the ring"))):
        y = 5.55 - 2.05 * k
        panel(c, 0.1, y - 0.95, 13.36, y + 0.95)
        c.arrow((4.35, y), (5.15, y), color=METAL, width=1.8)
        say(c, 11.45, y + 0.25, push[0])
        say(c, 11.45, y - 0.25, push[1])
    e = {"words": (None, ""), "r": 0.27, "size": "small"}
    y = 5.55
    alkene(c, (1.15, y), "A", "2", 0.95, hues=(P, METAL), **e)
    say(c, 2.13, y, "+")
    alkene(c, (3.1, y), "B", "2", 0.95, hues=(Q, METAL), **e)
    alkene(c, (6.3, y), "A", "B", 0.95, r=0.27, size="small")
    say(c, 7.25, y, "+")
    alkene(c, (8.2, y), "2", "2", 0.95, hues=(METAL, METAL), words=("", ""), r=0.27)
    y = 3.5
    pts = [(1.1, y - 0.3), (1.6, y + 0.35), (2.2, y + 0.5), (2.8, y + 0.35), (3.3, y - 0.3)]
    c.path(pts, color=P, width=2.4)
    for s, p in ((-1, pts[0]), (1, pts[-1])):
        q = (p[0] - 0.62 * -s, p[1] - 0.18)
        between(c, p, q, 2, 0.0, hue=METAL)
        half(c, q, "2", METAL, 0.2, "")
    arc_ring(c, (6.3, y), 0.6, 20, 340, P, 2.4)
    a, b = ((6.3 + 0.6 * math.cos(math.radians(t)), y + 0.6 * math.sin(math.radians(t))) for t in (20, -20))
    between(c, a, b, 2, 0.0, hue=P)
    say(c, 7.25, y, "+")
    alkene(c, (8.2, y), "2", "2", 0.95, hues=(METAL, METAL), words=("", ""), r=0.27)
    y = 1.45
    for x in (1.3, 3.0):
        arc_ring(c, (x, y), 0.5, 30, 330, RING, 2.4)
        a, b = ((x + 0.5 * math.cos(math.radians(t)), y + 0.5 * math.sin(math.radians(t))) for t in (30, -30))
        between(c, a, b, 2, 0.0, hue=RING)
    for j in range(3):
        x = 5.65 + 1.2 * j
        c.path([(x, y - 0.12), (x + 0.2, y + 0.2), (x + 0.4, y - 0.12), (x + 0.6, y + 0.2), (x + 0.8, y - 0.12)], color=RING, width=2.4)
        if j < 2:
            between(c, (x + 0.8, y - 0.12), (x + 1.2, y - 0.12), 2, 0.0, hue=RING)
    for x0, x1 in ((5.3, 5.65), (8.85, 9.2)):
        c.segment((x0, y - 0.12), (x1, y - 0.12), color=RING, width=2.0, dash="dashed")


@figure("i3-13-chance-against-wheel", size=(FULL, 2.45), aspect="auto", kind="particles",
        alt="Eight A and eight B on each side. Left, pairs by chance: two pairs of A with A, four of A with B and two of B with B, that is 25, 50 and 25 percent. Right, "
            "the wheel with a door for each: only A with B.")
def chance(c):
    page(c, FULL, 2.45)
    n = {"AA": 2, "AB": 4, "BB": 2}
    for x, title, get in ((0.1, "chance", n), (6.83, "a wheel with two doors", {"AB": 8})):
        panel(c, x, 0.1, x + 6.53, 6.12, title)
        kinds = [k for k, m in get.items() for _ in range(m)]
        for j, k in enumerate(kinds):
            p = (x + 0.95 + 1.55 * (j % 4), 4.6 - 1.2 * (j // 4))
            pair(c, (p[0] - 0.36, p[1]), (p[0] + 0.36, p[1]), k[0], k[1], 1, r=0.28, size="small")
    say(c, 3.36, 2.1, "A" + "$-$" + "A 25, A" + "$-$" + "B 50, B" + "$-$" + r"B 25 \%")
    say(c, 3.36, 1.4, "never more than half, and the rest")
    say(c, 3.36, 0.85, "cannot be opened again")
    say(c, 10.1, 2.1, "A" + "$-$" + r"B 100 \%, the ideal case")
    say(c, 10.1, 1.4, "one door for A, one door for B,")
    say(c, 10.1, 0.85, "and out only as a pair")


@figure("i3-13-two-partners-two-metals", size=(FULL, 2.25), aspect="auto", kind="mechanism",
        alt="Palladium in the middle. From the left comes R with the halogen X, by oxidative addition. From the right comes R prime with the metal M, which is magnesium, zinc, tin or "
            "boron, by transmetalation. Below, R and R prime leave together, and M and X are a salt.")
def two(c):
    page(c, FULL, 2.25)
    G, S = HUE["R"], HUE["R′"]
    y = 4.35
    m = (6.73, y - 0.35)
    r = 0.4
    pair(c, (1.0, y), (2.15, y), "R", "X", 1, r=r, hues=(G, CHLORINE))
    pair(c, (11.3, y), (12.45, y), "M", "R′", 1, r=r, hues=(None, S))
    half(c, m, "Pd", r=0.55)
    c.arrow((2.8, y), (5.95, m[1] + 0.12), color=G, width=1.8)
    c.arrow((10.65, y), (7.5, m[1] + 0.12), color=S, width=1.8)
    say(c, 4.3, y + 0.42, "oxidative addition")
    say(c, 9.15, y + 0.42, "transmetalation")
    say(c, 1.57, y - 0.8, "a carbon group with")
    say(c, 1.57, y - 1.22, "a halogen")
    say(c, 11.87, y - 0.8, "a carbon group with")
    say(c, 11.87, y - 1.22, "Mg, Zn, Sn or B")
    c.arrow((m[0], m[1] - 0.72), (m[0], 1.75), color=METAL, width=1.8)
    say(c, m[0] + 0.2, 2.45, "reductive elimination", pos="right")
    pair(c, (6.15, 1.1), (7.3, 1.1), "R", "R′", 1, r=r, hues=(G, S))
    say(c, 8.35, 1.1, "and")
    pair(c, (9.3, 1.1), (10.45, 1.1), "M", "X", 1, r=r, hues=(None, CHLORINE))
    say(c, 6.73, 0.35, "the new bond", size="small", color="mutedtext")
    say(c, 9.87, 0.35, "a salt", size="small", color="mutedtext")

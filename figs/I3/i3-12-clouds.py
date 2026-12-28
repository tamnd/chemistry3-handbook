"""I3, Chapter 12, Section 2: a metal without d electrons. fig:zng-no-giving-back, fig:zng-weak, fig:zng-four-clouds, fig:zng-count, fig:zng-hydrogen-leans,
fig:zng-check-weak."""

import math

from _i3 import CARBON, EMPTY, GIFT, HYDROGEN, METAL, SHORE, bold, flight, page, panel, say
from _i3_12 import CHAIN, core, field, front, wave, zigzag

from chb.figlib import FULL, figure, tint


def drop(c, o, way, long, wide, hue, full=True, light=0.6):
    """A lobe that begins at o and points along way. A full one has a colour, an empty one is white with a dashed line."""
    u = (math.cos(math.radians(way)), math.sin(math.radians(way)))
    pts = []
    for k in range(49):
        t = 2 * math.pi * k / 48
        s = (1 - math.cos(t)) / 2
        a, b = long * s, wide / 2 * math.sin(t) * (0.25 + 0.75 * s) * 1.25
        pts.append((o[0] + a * u[0] - b * u[1], o[1] + a * u[1] + b * u[0]))
    c.polygon(pts, fill=tint(hue, light) if full else "white", color=hue, width=1.2, dash="solid" if full else "dashed")


def level(c, x, y, words, held, hue, w=0.62, side=-1):
    flight(c, x, y, 1, hue, [held], w=w)
    say(c, x, y + 0.32 * side, words, size="footnotesize")


@figure("i3-12-alkene-without-giving-back", size=(FULL, 2.7), aspect="auto", kind="energy-profile",
        alt="Two panels of levels. Left a metal with two d electrons: one arrow goes from the full level of ethene to an empty level of the metal, and one from the d pair of the metal "
            "to the empty level of ethene. Right a metal without d electrons: only the first arrow is there.")
def giving(c):
    page(c, FULL, 2.7)
    for k, pair in enumerate((True, False)):
        x = 0.12 + 6.72 * k
        panel(c, x, 0.12, x + 6.5, 6.7, "two d electrons" if pair else "no d electron")
        a, b = x + 1.5, x + 4.7
        say(c, a, 5.8, "metal", color=METAL)
        say(c, b, 5.8, "ethene", color=GIFT)
        level(c, a, 4.6, "empty cloud", "", EMPTY, side=1)
        level(c, b, 4.9, "empty cloud", "", EMPTY, side=1)
        level(c, b, 1.35, "pair of the double bond", "ud", GIFT)
        level(c, a, 2.75, "pair of d electrons" if pair else "no electron here", "ud" if pair else "", METAL)
        c.arrow((b - 0.5, 1.55), (a + 0.55, 4.5), color=GIFT, width=2.0)
        say(c, b - 0.1, 2.75, "gives", color=GIFT, pos="right")
        if pair:
            c.arrow((a + 0.5, 2.95), (b - 0.55, 4.8), color=METAL, width=2.0)
            say(c, b - 0.75, 3.55, "gives back", color=METAL)


@figure("i3-12-weak-is-good", size=(4.4, 2.2), aspect="auto", kind="graph",
        alt="A curve like a hill. To the left the metal holds the alkene hardly at all and few units go in, to the right it holds it too strongly and few units go in. In the middle is "
            "the top.")
def weak(c):
    page(c, 4.4, 2.2)
    x0, y0, x1, y1 = 1.0, 1.35, 10.6, 5.0
    c.arrow((x0, y0), (x1 + 0.25, y0), width=1.1)
    c.arrow((x0, y0), (x0, y1 + 0.2), width=1.1)
    pts = [(x0 + 0.1 + (x1 - x0 - 0.3) * k / 80, y0 + 0.12 + 3.1 * math.exp(-((k / 80 - 0.42) / 0.2) ** 2)) for k in range(81)]
    c.path(pts, color=CHAIN, width=2.2)
    say(c, x0 + 0.15, y1 + 0.22, "units in a second", pos="right")
    for x, a, b in ((2.0, "hardly held", "it goes away again"), (5.4, "held for a moment", "it goes in"), (9.2, "held too strongly", "it stays where it is")):
        say(c, x, 0.88, a)
        say(c, x, 0.42, b, size="footnotesize", color="mutedtext")


def atom(c, p, word="", r=0.17, hue=CARBON):
    c.circle(p, r, fill=tint(hue, 0.6), color=hue, width=1.0)
    if word:
        say(c, *p, word, size="footnotesize")


M_AT, CHAIN_AT = (0.0, 0.0), (-1.25, 1.35)


def station(c, o, k, s=0.92, letters=True):
    """One of three stations of the step, seen from above: 1 the alkene lies in the empty place, 2 the pairs move, 3 the chain is longer."""
    at = lambda p: (o[0] + s * p[0], o[1] + s * p[1])
    m, a = at(M_AT), at(CHAIN_AT)
    if k == 1:
        near, far = at((0.68, 2.05)), at((1.62, 1.12))
        drop(c, m, 135, 1.55 * s, 0.8, GIFT)
        drop(c, m, 52, 1.55 * s, 0.85, EMPTY, False)
        mid = ((near[0] + far[0]) / 2, (near[1] + far[1]) / 2)
        lens(c, near, far, mid)
        drop(c, near, 120, 0.95 * s, 0.55, EMPTY, False)
        c.segment(near, far, color=CARBON, width=2.0)
    elif k == 2:
        near, far = at((0.12, 2.3)), at((1.38, 1.4))
        for p, q in ((m, a), (a, near), (m, far)):
            c.segment(p, q, color=GIFT, width=1.8, dash="dashed")
        c.segment(near, far, color=CARBON, width=2.0)
        middle(c, a, near)
        middle(c, m, far)
    else:
        near, far = at((0.3, 2.35)), at((1.3, 1.35))
        a = at((-0.9, 2.75))
        c.segment(m, far, color=GIFT, width=2.4)
        c.segment(near, far, color=CARBON, width=2.0)
        c.segment(near, a, color=GIFT, width=2.4)
        drop(c, m, 135, 1.55 * s, 0.8, EMPTY, False)
    tail = (a[0] - 0.95 * s, a[1] + 0.35 * s)
    wave(c, a, tail, high=0.08)
    atom(c, a)
    for p in (near, far):
        atom(c, p, hue=GIFT)
    core(c, m)


def middle(c, p, q):
    """A pair on the way: two dots in the middle of a line."""
    x, y = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    for s in (-1, 1):
        c.circle((x + 0.09 * s * u[0], y + 0.09 * s * u[1]), 0.06, fill=GIFT, color=GIFT)


def lens(c, p, q, mid):
    """The full cloud of the double bond on the side of the metal and on the far side."""
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    v = (-u[1], u[0])
    for s in (1, -1):
        pts = []
        for k in range(33):
            t = math.pi * k / 32
            a, b = -0.62 * d * math.cos(t), s * (0.06 + 0.42 * math.sin(t))
            pts.append((mid[0] + a * u[0] + b * v[0], mid[1] + a * u[1] + b * v[1]))
        c.polygon(pts, fill=tint(GIFT, 0.6), color=GIFT, width=1.1)


@figure("i3-12-four-clouds-of-the-step", size=(FULL, 2.35), aspect="auto", kind="orbital",
        alt="Three stations. First: at the zirconium a full cloud toward the chain and an empty cloud toward the ethene, at the ethene a full cloud between its carbon atoms and an empty "
            "one toward the chain. Second: two pairs are on their way in a ring of four. Third: the chain is longer, and the empty cloud is on the other side of the metal.")
def four(c):
    page(c, FULL, 2.35)
    for k in range(3):
        x = 2.35 + 4.5 * k
        station(c, (x, 1.65), k + 1)
        say(c, x, 5.55, bold(("before", "in the pass", "after")[k]))
    full(c, 2.6, 0.45, True)
    say(c, 3.1, 0.45, "full cloud: a pair is in it", pos="right", size="footnotesize")
    full(c, 7.7, 0.45, False)
    say(c, 8.2, 0.45, "empty cloud", pos="right", size="footnotesize")


def full(c, x, y, yes):
    c.rounded_rect(x - 0.3, y - 0.14, x + 0.3, y + 0.14, 0.13, color=GIFT if yes else EMPTY, width=1.1, fill=tint(GIFT, 0.6) if yes else "white", dash="solid" if yes else "dashed")


@figure("i3-12-count-14-16-14", size=(FULL, 2.1), aspect="auto", kind="structure",
        alt="Three stations. A cation with a methyl group and an empty place, count 14. The same with ethene, count 16. A cation with a propyl group on the other side and an empty place, "
            "count 14.")
def count(c):
    page(c, FULL, 2.1)
    for k, (a, b, n, sum_) in enumerate((("CH3", "empty", "14", "4 + 10 + 1 - 1"), ("CH3", "C2H4", "16", "4 + 10 + 1 + 2 - 1"), ("empty", "C3H7", "14", "4 + 10 + 1 - 1"))):
        x = 2.05 + 4.68 * k
        front(c, (x, 3.6), a, b)
        say(c, x, 1.25, bold(n), size="large")
        say(c, x, 0.6, f"${sum_}$", size="footnotesize")
        if k < 2:
            c.arrow((x + 2.02, 1.25), (x + 2.66, 1.25), width=1.4)


@figure("i3-12-hydrogen-leans-in", size=(3.9, 2.0), aspect="auto", kind="structure",
        alt="Titanium with a chain of two carbon atoms. The chain bends back, and a hydrogen atom of the second carbon atom lies near the titanium. The angle at the first carbon atom "
            "is 85.9 degrees. Beside it in light lines the ethyl group as one would expect it, with 109 degrees.")
def leans(c):
    page(c, 3.9, 2.0)
    m, a = (2.2, 1.6), (5.6, 1.6)
    long = 2.45
    e = math.radians(180 - 85.9)
    b = (a[0] + long * math.cos(e), a[1] + long * math.sin(e))
    f = math.radians(180 - 109)
    d = (a[0] + long * math.cos(f), a[1] + long * math.sin(f))
    c.segment(a, d, color="light", width=3.0)
    c.circle(d, 0.24, fill="white", color=SHORE, width=1.0, dash="dashed")
    say(c, d[0] + 0.4, d[1], "expected: about 109°", pos="right", size="footnotesize", color="mutedtext")
    h = (b[0] - 1.45, b[1] - 0.72)
    c.segment(m, a, color=CARBON, width=2.6)
    c.segment(a, b, color=CARBON, width=2.6)
    c.segment(b, h, color=CARBON, width=2.2)
    c.segment(m, h, color=EMPTY, width=1.8, dash="dashed")
    pts = [(a[0] + 0.62 * math.cos(math.radians(t)), a[1] + 0.62 * math.sin(math.radians(t))) for t in [180 - 85.9 * k / 16 for k in range(17)]]
    c.path(pts, color="ink", width=0.9)
    say(c, a[0] - 0.95, a[1] + 0.62, "85.9°", size="footnotesize")
    for p, w, r, hue in ((a, r"$\mathrm{C}$", 0.28, CARBON), (b, r"$\mathrm{C}$", 0.28, CARBON), (h, r"$\mathrm{H}$", 0.22, HYDROGEN)):
        c.circle(p, r, fill=tint(hue, 0.65), color=hue, width=1.1)
        say(c, *p, w, size="footnotesize")
    core(c, m, "Ti", 0.38)
    say(c, 0.2, 4.6, "The C-H pair is shared", pos="right", size="footnotesize", color=EMPTY)
    say(c, 0.2, 4.2, "by three atoms.", pos="right", size="footnotesize", color=EMPTY)
    say(c, a[0] + 0.45, a[1] - 0.1, "first carbon atom", pos="right", size="footnotesize")


@figure("i3-12-check-why-weak", size=(FULL, 1.8), aspect="auto", kind="structure",
        alt="Three metals with ethene. A: one arrow from ethene to the metal, and an alkyl group beside it. B: two strong arrows, one each way, and an alkyl group. C: one arrow, and a "
            "chloride in the place of the alkyl group.")
def check(c):
    page(c, FULL, 1.8)
    for k, (word, back) in enumerate((("alkyl", False), ("alkyl", True), ("Cl", False))):
        x = 1.75 + 4.55 * k
        say(c, x - 1.45, 4.2, bold("ABC"[k]), size="large")
        m = (x, 1.0)
        left = (x - 0.95, 2.45)
        c.segment(m, left, color=CARBON, width=1.8)
        if word == "alkyl":
            zigzag(c, left, 3, step=0.42, rise=0.2, turn=125)
            say(c, left[0] - 0.32, left[1] - 0.25, "alkyl", pos="left", size="footnotesize")
        else:
            field(c, left[0], left[1] + 0.15, "Cl")
        p, q = (x + 0.75, 3.05), (x + 1.85, 2.0)
        for t in (-1, 1):
            c.segment((p[0] + 0.055 * t, p[1] + 0.055 * t), (q[0] + 0.055 * t, q[1] + 0.055 * t), color=CARBON, width=1.6)
        for r in (p, q):
            atom(c, r)
        a, b = (x + 1.12, 2.28), (x + 0.32, 1.35)
        if back:
            c.arrow((a[0] - 0.14, a[1] + 0.12), (b[0] - 0.12, b[1] + 0.12), color=GIFT, width=3.0)
            c.arrow((b[0] + 0.16, b[1] - 0.12), (a[0] + 0.18, a[1] - 0.12), color=METAL, width=3.0)
            say(c, x + 1.95, 2.85, "147 pm", size="footnotesize")
        else:
            c.arrow(a, b, color=GIFT, width=1.7)
        core(c, m, "M")

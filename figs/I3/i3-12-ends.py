"""I3, Chapter 12: ends, walks, the summary and three problems. fig:zng-three-ends, fig:zng-walk-branches, fig:zng-summary, fig:zng-count-card,
fig:zng-judge, fig:zng-taking-turns."""

import math

from _i3 import CARBON, EMPTY, GIFT, HYDROGEN, METAL, SHORE, WRONG, bold, cross, curl, page, panel, say
from _i3_01 import table
from _i3_12 import BAD, CHAIN, GOOD, core, field, front, oval, strokes, wave

from chb.figlib import FULL, figure, tint


def atom(c, p, word, hue=CARBON, r=0.24):
    c.circle(p, r, fill=tint(hue, 0.72), color=hue, width=1.1)
    say(c, *p, word, size="footnotesize")


def link(c, p, q, hue=CARBON, double=False, dash="solid"):
    """A bond, one line or two."""
    d = math.dist(p, q)
    u = (-(q[1] - p[1]) / d * 0.06, (q[0] - p[0]) / d * 0.06)
    for k in (1, -1) if double else (0,):
        c.segment((p[0] + k * u[0], p[1] + k * u[1]), (q[0] + k * u[0], q[1] + k * u[1]), color=hue, width=1.7, dash=dash)


def alkene(c, x, y):
    """A chain with a double bond at its end."""
    p, q = (x, y), (x + 0.75, y + 0.3)
    link(c, p, q, double=True)
    wave(c, q, (x + 1.95, y), width=1.8)
    atom(c, p, "C")
    atom(c, q, "C")


@figure("i3-12-three-ends", size=(FULL, 3.1), aspect="auto", kind="mechanism",
        alt="Three panels, each with before above and after below. First, a hydrogen atom of the second carbon atom goes to zirconium; the chain leaves with a double bond and the metal has "
            "H. Second, the hydrogen atom goes to a propene beside it; the metal has a propyl group. Third, a hydrogen molecule and the metal and the chain form a ring of four; the metal has "
            "H and the chain leaves without a double bond.")
def ends(c):
    page(c, FULL, 3.1)
    for k, title in enumerate(("hydrogen to the metal", "to the next propene", "hydrogen from outside")):
        x = 0.15 + 4.45 * k
        panel(c, x, 0.2, x + 4.3, 7.65, title)
        c.arrow((x + 2.15, 3.35), (x + 2.15, 2.65), width=1.5)
        m = (x + 0.75, 5.3)
        a = (x + 1.75, 5.3)
        if k < 2:
            b = (x + 2.45, 5.75) if k else (x + 2.35, 5.9)
            h = (x + 2.2, 4.75) if k else (x + 1.45, 6.3)
            link(c, m, a)
            link(c, a, b)
            link(c, b, h)
            wave(c, b, (x + 4.0, b[1] - 0.25), width=1.8)
        if k == 0:
            curl(c, (h[0] - 0.28, h[1]), (m[0] + 0.1, m[1] + 0.4), 0.18, hue=HYDROGEN)
            atom(c, h, "H", HYDROGEN, 0.2)
        if k == 1:
            p, q = (x + 1.05, 4.2), (x + 1.85, 4.05)
            link(c, m, p, GIFT, dash="dashed")
            link(c, p, q, GIFT, double=True)
            link(c, q, (x + 2.65, 3.75), GIFT)
            curl(c, (h[0] - 0.05, h[1] - 0.25), (q[0] + 0.2, q[1] + 0.2), -0.06, hue=HYDROGEN)
            atom(c, h, "H", HYDROGEN, 0.2)
            atom(c, p, "C", GIFT)
            atom(c, q, "C", GIFT)
            say(c, x + 2.72, 3.72, r"$\mathrm{CH_3}$", pos="right", size="footnotesize")
        if k == 2:
            g, f = (x + 1.75, 4.25), (x + 0.75, 4.25)
            for s, t in ((m, a), (a, g), (g, f), (f, m)):
                link(c, s, t, HYDROGEN if s in (g, f) or t in (g, f) else CARBON, dash="dashed")
            wave(c, a, (x + 3.7, 5.6), width=1.8)
            atom(c, g, "H", HYDROGEN, 0.2)
            atom(c, f, "H", HYDROGEN, 0.2)
        else:
            atom(c, b, "C")
        atom(c, a, "C")
        core(c, m)
        n = (x + 0.6, 1.9)
        if k == 1:
            c.segment(n, (n[0] + 0.7, n[1]), color=CARBON, width=1.7)
            field(c, n[0] + 1.05, n[1], "C3H7")
        else:
            link(c, n, (n[0] + 0.8, n[1]))
            atom(c, (n[0] + 0.8, n[1]), "H", HYDROGEN, 0.2)
        core(c, n)
        if k < 2:
            alkene(c, x + 1.6, 0.85)
        else:
            link(c, (x + 1.35, 0.85), (x + 2.0, 0.95))
            wave(c, (x + 2.0, 0.95), (x + 3.7, 0.85), width=1.8)
            atom(c, (x + 1.35, 0.85), "H", HYDROGEN, 0.2)
            atom(c, (x + 2.0, 0.95), "C")


def nickel(c, o, low=0.55):
    """Nickel with its two nitrogen neighbours on the left."""
    for s in (1, -1):
        p = (o[0] - 0.75, o[1] + s * low)
        c.segment(p, o, color="#1D4ED8", width=1.5)
        c.circle(p, 0.2, fill="#DBEAFE", color="#1D4ED8", width=1.0)
        say(c, *p, "N", size="footnotesize")
    core(c, o, "Ni")


def steps(p, n, start=1, step=0.45, rise=0.28):
    return [(p[0] + k * step, p[1] + (rise if k % 2 else 0) * start) for k in range(n)]


@figure("i3-12-walk-makes-branches", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Two rows. Above, nickel sits on the last carbon atom of a chain; after the next ethene the chain is straight and two carbon atoms longer. Below, nickel sits on the second carbon "
            "atom; after the next ethene the old end of the chain hangs beside it as a methyl branch.")
def walk(c):
    page(c, FULL, 2.7)
    for y, walked, words in ((4.95, False, "stays at the end"), (1.6, True, "has walked one place")):
        o = (1.4, y)
        say(c, 0.45, y + 1.35, bold(words), pos="right")
        pts = steps((2.3, y), 6)
        if walked:
            end = (2.3, y - 0.65)
            c.path([end, *pts], color=CHAIN, width=2.0)
            c.circle(end, 0.12, fill=BAD, color=BAD)
        else:
            c.path(pts, color=CHAIN, width=2.0)
        c.segment(o, pts[0], color=CARBON, width=1.7)
        wave(c, pts[-1], (5.4, y + 0.28), width=2.0)
        nickel(c, o)
        c.arrow((5.9, y), (7.3, y), width=1.5)
        say(c, 6.6, y + 0.35, "ethene", color=GIFT, size="footnotesize")
        o = (8.6, y)
        new = steps((9.45, y), 2)
        rest = steps((9.45 + 0.9, y), 5)
        c.segment(o, new[0], color=CARBON, width=1.7)
        c.path([*new, rest[0]], color=GIFT, width=2.6)
        c.path(rest, color=CHAIN, width=2.0)
        wave(c, rest[-1], (13.1, y), width=2.0)
        if walked:
            end = (rest[0][0], y - 0.65)
            c.segment(rest[0], end, color=CHAIN, width=2.0)
            c.circle(end, 0.12, fill=BAD, color=BAD)
            say(c, end[0] + 0.25, end[1], "a branch", pos="right", color=BAD, size="footnotesize")
        for q in new:
            c.circle(q, 0.09, fill=GIFT, color=GIFT)
        nickel(c, o)
    c.segment((0.4, 3.35), (13.1, 3.35), color="light", width=0.8)


@figure("i3-12-summary-metal-writes", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="A table with two columns, what the metal has and what the chain shows. Rings with half a turn: isotactic. Rings with a mirror: syndiotactic. Two loose rings: atactic. The rings "
            "decide: two r side by side. The last unit decides: one r. One kind of place: spread 2. More ends: shorter chains. A metal that walks: branches.")
def summary(c):
    page(c, FULL, 2.75)
    rows = (("The metal", "The chain"), ("two rings, half a turn apart", "all groups on one side: isotactic"), ("two rings, a mirror apart", "groups in turn: syndiotactic"),
            ("two loose rings", "no order: atactic"), ("The rings decide.", "an error has two $r$: $mrrm$"), ("The last unit decides.", "an error has one $r$: $mmrm$"),
            ("one kind of place", r"$M_\mathrm{w}/M_\mathrm{n} = 2$"), ("more ends in a second", "shorter chains"), ("a metal that walks", "branches"))
    table(c, 0.4, 6.7, (5.8, 6.8), rows, h=0.7)


@figure("i3-12-problem-count-card", size=(FULL, 3.1), aspect="auto", kind="structure",
        alt="Five stations, each a zirconium cation between two rings. 1 methyl and an empty place. 2 methyl and ethene. 3 propyl and an empty place. 4 hydrogen and propene. 5 hydrogen and "
            "an empty place. Under each are two empty fields, count and d electrons.")
def card(c):
    page(c, FULL, 3.1)
    places = ((2.3, 6.35), (6.75, 6.35), (11.2, 6.35), (4.5, 2.5), (9.0, 2.5))
    for k, ((x, y), (a, b)) in enumerate(zip(places, (("CH3", "empty"), ("CH3", "C2H4"), ("C3H7", "empty"), ("H", "C3H6"), ("H", "empty")), strict=True)):
        front(c, (x, y), a, b, s=0.92)
        say(c, x - 1.6, y + 0.9, bold(str(k + 1)))
        for q, words in ((x - 1.0, "count"), (x + 1.0, "d electrons")):
            c.rounded_rect(q - 0.45, y - 1.95, q + 0.45, y - 1.4, 0.06, fill="white", color=SHORE, width=1.0)
            say(c, q, y - 2.2, words, size="footnotesize", color="mutedtext")


@figure("i3-12-problem-judge-three", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Three drawings. A: zirconium(IV) and ethene with one arrow from ethene to the metal and one back. B: zirconium between two tilted rings, the chain on the closed side and ethene on "
            "the open side, opposite each other. C: a chain with three strokes up and then five down, with the words: the rings decide.")
def judge(c):
    page(c, FULL, 2.35)
    for k in range(3):
        x = 0.15 + 4.45 * k
        panel(c, x, 0.3, x + 4.3, 5.75)
        say(c, x + 0.35, 5.3, bold("ABC"[k]))
    m, e = (1.05, 3.1), (3.35, 3.1)
    for s in (0.55, -0.55):
        atom(c, (e[0], e[1] + s), "C", GIFT)
    for t in (-0.06, 0.06):
        c.segment((e[0] + t, e[1] - 0.31), (e[0] + t, e[1] + 0.31), color=GIFT, width=1.6)
    core(c, m, "Zr^{4+}", r=0.5)
    c.arrow((e[0] - 0.35, 3.35), (m[0] + 0.62, 3.35), color=GIFT, width=1.6)
    c.arrow((m[0] + 0.62, 2.85), (e[0] - 0.35, 2.85), color=METAL, width=1.6)
    say(c, 2.3, 1.0, "gives and gives back")
    o = (6.7, 3.2)
    for s in (1, -1):
        way = math.radians(s * 115)
        p = (o[0] + 1.15 * math.cos(way), o[1] + 1.15 * math.sin(way))
        c.segment(o, p, color=SHORE, width=1.3)
        oval(c, *p, 0.75, 0.17, lean=s * 25)
    c.segment(o, (o[0] - 0.75, o[1]), color=CARBON, width=1.7)
    c.segment(o, (o[0] + 0.8, o[1]), color=CARBON, width=1.7, dash="dashed")
    field(c, o[0] - 1.2, o[1], "chain")
    field(c, o[0] + 1.25, o[1], "C2H4")
    core(c, o)
    say(c, 6.75, 1.0, "ready for the step")
    strokes(c, 9.5, 3.4, "uuuddddd", step=0.48, high=0.5, size="footnotesize")
    say(c, 11.2, 1.0, "The rings decide.")


@figure("i3-12-problem-taking-turns", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Zirconium between two rings. On its left side only the stroke up is allowed, the stroke down is crossed out. On its right side both strokes are allowed, one half each. Two bent "
            "arrows say that the chain changes the side after each unit.")
def turns(c):
    page(c, FULL, 2.2)
    o = (6.75, 3.0)
    for x, title in ((0.4, "left side: only one face"), (9.0, "right side: a coin")):
        panel(c, x, 1.0, x + 4.05, 4.9, title)
        c.segment((x + 0.6, 2.75), (x + 3.45, 2.75), color=CHAIN, width=1.7)
        for q, way, hue in ((x + 1.3, 1, GOOD), (x + 2.75, -1, BAD)):
            c.segment((q, 2.75), (q, 2.75 + 0.7 * way), color=hue, width=2.0)
            c.circle((q, 2.75 + 0.7 * way), 0.1, fill=hue if way > 0 else "white", color=hue, width=1.4)
        if x < 5:
            cross(c, x + 2.75, 2.4, r=0.32, colour=WRONG)
        else:
            say(c, x + 1.3, 1.5, r"$\frac{1}{2}$")
            say(c, x + 2.75, 1.5, r"$\frac{1}{2}$")
    for s in (1, -1):
        c.segment(o, (o[0], o[1] + s * 1.0), color=SHORE, width=1.3)
        oval(c, o[0], o[1] + s * 1.05, 0.75, 0.22)
        c.segment(o, (o[0] + s * 0.85, o[1]), color=EMPTY, width=1.4, dash="dashed")
    core(c, o)
    curl(c, (o[0] - 1.6, 4.3), (o[0] + 1.6, 4.3), 0.55, hue=METAL)
    curl(c, (o[0] + 1.6, 1.6), (o[0] - 1.6, 1.6), 0.55, hue=METAL)
    say(c, 6.75, 0.3, "The chain changes the side after each unit.", size="footnotesize")

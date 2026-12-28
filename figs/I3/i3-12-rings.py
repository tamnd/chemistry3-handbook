"""I3, Chapter 12, Section 3: two tilted rings and their quarters. fig:zng-tilted, fig:zng-parallel, fig:zng-helper, fig:zng-many-one, fig:zng-quadrants,
fig:zng-face. The crystal is record 2003328 of the Crystallography Open Database."""

import math

from _i3 import CARBON, EMPTY, GIFT, HYDROGEN, METAL, SHORE, WRONG, bold, cross, page, say
from _i3_complex import draw, laid
from _i3_12 import CHAIN, core, field, front, middles, oval, wave, zirconocene

from chb.figlib import FULL, figure, tint


@figure("i3-12-tilted-sandwich", size=(FULL, 2.7), aspect="auto", kind="crystal",
        alt="Zirconocene dichloride. Left from the side: two rings of five carbon atoms lean apart like an open book, with 129.5 degrees between the lines to their middles, and the two "
            "chlorine atoms, one behind the other, stand in the opening. Right from the front: the rings above and below, chlorine left and right with 97 degrees between them.")
def tilted(c):
    page(c, FULL, 2.7)
    mol, s = zirconocene(), 0.62
    o = (3.2, 3.75)
    side = laid((mol.atoms, mol.bonds), (0, 0, 0), (0, 1, 0), (0, 0, 1))
    at = draw(c, o, side, turn=0, tilt=0, scale=s, letters=("Cl",))
    rings = [laid(([("C", p)], []), (0, 0, 0), (0, 1, 0), (0, 0, 1)).atoms[0][1] for p in middles()]
    ends = [(o[0] + s * p[1], o[1] + s * p[2]) for p in rings]
    for e in ends:
        c.segment(o, e, color="ink", width=1.0, dash="dashed")
    core(c, o, r=0.36)
    a = [math.degrees(math.atan2(e[1] - o[1], e[0] - o[0])) for e in ends]
    lo, hi = sorted(v % 360 for v in a)
    c.path([(o[0] + 0.72 * math.cos(math.radians(lo + (hi - lo) * k / 30)), o[1] + 0.72 * math.sin(math.radians(lo + (hi - lo) * k / 30))) for k in range(31)], color="ink", width=0.9)
    say(c, o[0] - 0.85, o[1], "129.5°", pos="left")
    say(c, 3.4, 0.85, bold("from the side"))
    say(c, 3.4, 0.4, "without hydrogen atoms", size="footnotesize", color="mutedtext")
    o = (10.1, 3.75)
    face = laid((mol.atoms, mol.bonds), (0, 0, 0), (1, 0, 0), (0, 0, 1))
    at = draw(c, o, face, turn=0, tilt=0, scale=s, letters=("Cl",))
    for p, name in ((at[1], 1), (at[2], -1)):
        say(c, p[0] + 0.45 * name, p[1] - 0.42, "245 pm", size="footnotesize", pos="right" if name > 0 else "left")
    say(c, 10.1, 0.85, bold("from the front"))
    say(c, 10.1, 0.4, "97° between the two bonds, which lean to you", size="footnotesize", color="mutedtext")


def sandwich(c, o, lean, word, wide=1.0, high=1.3, s=1.0):
    """Two rings from the side, each leaning by lean degrees from the flat position."""
    for k in (1, -1):
        way = math.radians(90 + lean) if k > 0 else math.radians(270 - lean)
        p = (o[0] + high * math.cos(way), o[1] + high * math.sin(way))
        c.segment(o, p, color=SHORE, width=1.3)
        oval(c, *p, wide * s, 0.2 * s, lean=k * lean)
    core(c, o, word)


@figure("i3-12-parallel-and-tilted", size=(FULL, 2.35), aspect="auto", kind="structure",
        alt="Left iron between two parallel rings, count 8 plus 10 is 18, and no room. Right zirconium between two tilted rings, count 4 plus 10 is 14, with two more neighbours in the "
            "opening, which make 16.")
def parallel(c):
    page(c, FULL, 2.35)
    sandwich(c, (2.6, 3.75), 0, "Fe")
    say(c, 2.6, 1.45, "$8 + 10 = 18$")
    say(c, 2.6, 0.85, bold("closed"))
    o = (8.6, 3.75)
    sandwich(c, o, 25, "Zr")
    for y in (0.62, -0.62):
        p = (o[0] + 1.75, o[1] + y)
        c.segment(o, p, color=CARBON, width=1.7)
        c.circle(p, 0.3, fill="white", color=EMPTY, width=1.3, dash="dashed")
        say(c, *p, "X", size="small")
    core(c, o)
    say(c, 10.85, 3.95, "room for two", pos="right", size="footnotesize", color=EMPTY)
    say(c, 10.85, 3.55, "neighbours", pos="right", size="footnotesize", color=EMPTY)
    say(c, 8.9, 1.45, "$4 + 10 = 14$, and with two neighbours 16")
    say(c, 8.9, 0.85, bold("open on one side"))


@figure("i3-12-helper-opens-a-place", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="Three stations. Zirconium between two rings with two chlorides, count 16. The same with two methyl groups, count 16. A cation with one methyl group and an empty place, count "
            "14, and near it a large anion.")
def helper(c):
    page(c, FULL, 2.3)
    y = 3.95
    for k, (a, b, plus) in enumerate((("Cl", "Cl", False), ("CH3", "CH3", False), ("CH3", "empty", True))):
        x = 1.75 + 4.15 * k
        front(c, (x, y), a, b, plus=plus)
        say(c, x, 1.75, bold(("16", "16", "14")[k]), size="large")
        if k < 2:
            c.arrow((x + 1.62, y), (x + 2.52, y), width=1.4)
    oval(c, 12.45, 2.35, 0.78, 0.42, fill="#F1F5F9", hue=METAL)
    say(c, 12.45, 2.35, "anion", size="footnotesize")
    say(c, 3.85, 0.95, "the helper brings", size="footnotesize")
    say(c, 3.85, 0.5, "alkyl groups", size="footnotesize")
    say(c, 8.0, 0.95, "the helper takes a neighbour", size="footnotesize")
    say(c, 8.0, 0.5, "with its pair", size="footnotesize")


@figure("i3-12-many-sites-one-site", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Left the edge of a crystal with a step. Three titanium atoms are marked: at a corner with two neighbours, at an edge with three, in a step with four. Right three equal "
            "metallocene molecules in a solution.")
def sites(c):
    page(c, FULL, 2.4)
    say(c, 3.4, 5.7, bold("edge of a crystal"))
    say(c, 10.2, 5.7, bold("metallocene in solution"))
    d, x0, y0 = 0.78, 0.75, 0.75
    solid = [(i, j) for j in range(6) for i in range((7, 7, 5, 5, 3, 3)[j])]
    have = set(solid)
    for i, j in solid:
        for a, b in ((1, 0), (0, 1)):
            if (i + a, j + b) in have:
                c.segment((x0 + d * i, y0 + d * j), (x0 + d * (i + a), y0 + d * (j + b)), color=SHORE, width=1.0)
    spots = {}
    for i, j in solid:
        p = (x0 + d * i, y0 + d * j)
        spots[i, j] = p
        c.circle(p, 0.17, fill="#E2E8F0", color=SHORE, width=0.8)
    for q, name in (((2, 5), "1"), ((3, 3), "2"), ((2, 3), "3")):
        p = spots[q]
        c.circle(p, 0.3, fill=tint((GIFT, HYDROGEN, WRONG)[int(name) - 1], 0.7), color=(GIFT, HYDROGEN, WRONG)[int(name) - 1], width=1.4)
        say(c, *p, "Ti", size="footnotesize")
    for x, y in ((8.6, 4.0), (11.6, 4.0), (10.1, 1.9)):
        front(c, (x, y), "chain", "empty", s=0.78, ring="")


def quarters(c, o, r, words=True):
    """The front of the metal cut into four quarters. Two are full: top left and bottom right."""
    x, y = o
    for a, b in ((-1, 1), (1, -1)):
        c.polygon([(x, y), (x + a * r, y), (x + a * r, y + b * r), (x, y + b * r)], fill=tint(SHORE, 0.55), color=None)
    c.rounded_rect(x - r, y - r, x + r, y + r, 0.08, color=SHORE, width=1.0)
    c.segment((x - r, y), (x + r, y), color=SHORE, width=1.0, dash="dashed")
    c.segment((x, y - r), (x, y + r), color=SHORE, width=1.0, dash="dashed")
    if words:
        for a, b, w in ((-1, 1, "full"), (1, -1, "full"), (1, 1, "room"), (-1, -1, "room")):
            say(c, x + 0.62 * a * r, y + 0.86 * b * r, w, size="footnotesize", color="ink" if w == "full" else EMPTY)


@figure("i3-12-quadrants-of-the-rings", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Left a square cut into four quarters with the metal in the middle. The quarters top left and bottom right are full, the others have room, and left and right of the metal are two "
            "places. Right two shapes of rings from the front: with half a turn the full quarters change places, with a mirror they lie side by side.")
def quadrants(c):
    page(c, FULL, 2.7)
    o, r = (3.3, 3.55), 2.55
    quarters(c, o, r)
    for a, b in ((-1, 1), (1, -1)):
        oval(c, o[0] + a * 0.95, o[1] + b * 1.2, 1.25, 0.24, lean=0)
        oval(c, o[0] + a * 0.15, o[1] + b * 1.2, 0.62, 0.2, fill="white")
    for k, w in ((-1, "place 1"), (1, "place 2")):
        c.rounded_rect(o[0] + k * 1.35 - 0.62, o[1] - 0.26, o[0] + k * 1.35 + 0.62, o[1] + 0.26, 0.2, fill="white", color=EMPTY, width=1.2, dash="dashed")
        say(c, o[0] + k * 1.35, o[1], w, size="footnotesize", color=EMPTY)
    core(c, o)
    say(c, 3.3, 0.55, "seen from the front")
    for x, title, full_, below in ((8.4, "half a turn", ((-1, 1), (1, -1)), "same face, isotactic"), (11.75, "a mirror", ((-1, -1), (1, -1)), "faces in turn, syndiotactic")):
        q, h = (x, 3.75), 0.95
        for a, b in full_:
            c.polygon([q, (q[0] + a * h, q[1]), (q[0] + a * h, q[1] + b * h), (q[0], q[1] + b * h)], fill=tint(SHORE, 0.55), color=None)
        c.rounded_rect(q[0] - h, q[1] - h, q[0] + h, q[1] + h, 0.05, color=SHORE, width=1.0)
        c.segment((q[0] - h, q[1]), (q[0] + h, q[1]), color=SHORE, width=0.9)
        if title == "a mirror":
            c.segment((q[0], q[1] - h - 0.3), (q[0], q[1] + h + 0.3), color="ink", width=1.3, dash="dashed")
        else:
            c.segment((q[0], q[1] - h), (q[0], q[1] + h), color=SHORE, width=0.9)
            pts = [(q[0] + 0.42 * math.cos(math.radians(t)), q[1] + 0.42 * math.sin(math.radians(t))) for t in range(160, -11, -10)]
            c.path(pts, color="ink", width=1.3)
            c.arrow(pts[-2], (pts[-1][0] - 0.02, pts[-1][1] - 0.08), color="ink", width=1.3)
            c.circle(q, 0.06, fill="ink", color="ink")
        say(c, x, 5.35, bold(title))
        say(c, x, 2.05, below, size="footnotesize")


@figure("i3-12-face-of-propene", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Twice the front of the metal with its four quarters. The chain sits left and hangs down in the quarter with room. Left picture: the methyl group of the propene points up, away "
            "from the chain. Right picture: it points down, on the side of the chain, and a double arrow marks that they are too close.")
def face(c):
    page(c, FULL, 2.7)
    r = 2.3
    for k in range(2):
        o = (3.35 + 6.8 * k, 3.7)
        quarters(c, o, r, words=False)
        a = (o[0] - 1.05, o[1])
        c.segment(o, a, color=CARBON, width=2.2)
        c.segment(a, (a[0] + 0.1, a[1] - 0.75), color=CHAIN, width=2.2)
        wave(c, (a[0] + 0.1, a[1] - 0.75), (a[0] - 0.5, a[1] - 2.0), width=2.2)
        c.circle(a, 0.2, fill=tint(CARBON, 0.6), color=CARBON, width=1.0)
        p, q = (o[0] + 0.95, o[1]), (o[0] + 1.75, o[1])
        for t in (-0.06, 0.06):
            c.segment((p[0], p[1] + t), (q[0], q[1] + t), color=GIFT, width=1.7)
        way = 1 if k == 0 else -1
        g = (p[0] - 0.12, p[1] + way * 0.98)
        c.segment(p, g, color=GIFT, width=2.0)
        for e in (p, q):
            c.circle(e, 0.18, fill=tint(GIFT, 0.6), color=GIFT, width=1.0)
        field(c, *g, "CH3")
        core(c, o)
        say(c, a[0] - 0.15, a[1] - 2.0, "chain", pos="right", size="footnotesize")
        if k:
            c.arrow((o[0], g[1]), (g[0] - 0.42, g[1]), color=WRONG, width=1.5)
            c.arrow((o[0], g[1]), (a[0] + 0.12, g[1]), color=WRONG, width=1.5)
            cross(c, o[0] - 0.1, 0.85)
            say(c, o[0] + 0.2, 0.85, "too close: rare", pos="right")
        else:
            say(c, o[0], 0.85, "away from the chain: this one goes in")
    say(c, 6.75, 0.3, "grey quarters are full of a ring", size="footnotesize", color="mutedtext")

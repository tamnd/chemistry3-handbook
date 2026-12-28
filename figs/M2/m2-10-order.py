"""M2 Chapter 10, Sections 10.5 and 10.6: zirconia with empty places, faults that order, the end of a phase, and the summary."""

from _m2 import Scene
from _m2_10 import *
from chb.figlib import WIDE


def space(c, scene, ions, s, rods=()):
    """Ions of a cell in space from back to front. ions holds (place, name); a name with a leading 0 is an empty place."""
    for p, q, ink, w in rods:
        c.segment(scene.on(p), scene.on(q), color=ink, width=w)
    for p, name in sorted(ions, key=lambda t: scene.deep(t[0])):
        x, y = scene.on(p)
        if name[0] == "0":
            empty(c, x, y, name[1:], s, 1.6)
        else:
            ion(c, x, y, name, s)


EDGES = [((i, j, 0), (i, j, 1)) for i in (0, 1) for j in (0, 1)] + [((i, 0, j), (i, 1, j)) for i in (0, 1) for j in (0, 1)] + [((0, i, j), (1, i, j)) for i in (0, 1) for j in (0, 1)]


@figure("m2-10-zirconia-with-gaps", size=(FULL, 2.75), aspect="auto", kind="structure",
        alt="A cube with metal ions at its corners and in the middle of its faces, and eight places for oxygen inside. Two of the zirconium ions with four charges are exchanged for yttrium ions with three charges, and one of the eight oxygen places is empty.")
def zirconia(c):
    page(c, FULL, 2.75)
    v = Scene(c, (3.75, 3.55), 4.3, 24, 14)
    metal = [(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)] + [(.5, .5, 0), (.5, .5, 1), (.5, 0, .5), (.5, 1, .5), (0, .5, .5), (1, .5, .5)]
    ions = [(p, "Y3+" if p in ((.5, 0, .5), (1, 1, 1)) else "Zr4+") for p in metal]
    ions += [((a, b, d), "0O2-" if (a, b, d) == (.75, .25, .75) else "O2-") for a in (.25, .75) for b in (.25, .75) for d in (.25, .75)]
    space(c, v, ions, 0.78, [(p, q, "#9CA3AF", 1.0) for p, q in EDGES])
    for k, (name, a, b) in enumerate((("Zr4+", "zirconium ion", "0"), ("Y3+", "yttrium ion in its place", "$-1$"), ("O2-", "oxide ion", "0"), ("0O2-", "empty oxygen place", "$+2$"))):
        y = 5.35 - 1.0 * k
        if name[0] == "0":
            empty(c, 8.0, y, name[1:], 0.7, 1.6)
        else:
            ion(c, 8.0, y, name, 0.7)
        words(c, 8.65, y, a, "right")
        words(c, 13.1, y, b, "left")
    words(c, 13.1, 6.15, "charge that counts", "left", "mutedtext")
    note(c, 13.35, 0.45, "ideal cell, with more yttrium than usual")


@figure("m2-10-gaps-against-yttria", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Share of empty oxygen places in percent against the mole percent of yttrium oxide. The curve rises from 0 to 7.4 at 17.5 mole percent and bends down a little. Marked are 3 mole percent with 1.5, 8 mole percent with 3.7, and the crystal of a database record with 13.8 mole percent and 6.05.")
def against(c):
    page(c, FULL, 2.75)
    at = plot(c, 1.45, 1.3, 8.0, 4.85, (0, 18), (0, 8), (0, 3, 6, 9, 12, 15, 18), (0, 2, 4, 6, 8), "mole percent of Y$_2$O$_3$", "empty oxygen places in percent")
    curve(c, at, lambda m: yttria(m / 100)[2], 0, 17.5, TEAL, 2.2)
    for m, t in ((3, "tough ceramic"), (8, "lets oxygen through")):
        p = at(m, yttria(m / 100)[2])
        dot(c, p, TEAL, 0.12, True)
        words(c, p[0] + 0.25, p[1] - 0.25, t, "right", TEAL)
    m = 100 * 0.242 / (2 - 0.242)
    dot(c, at(m, 100 * (2 - 1.879) / 2), "ink", 0.12)
    words(c, at(m, 0)[0] + 0.25, at(0, 6.05)[1] - 0.25, "a crystal measured with X-rays", "right")


@figure("m2-10-four-gaps-together", size=(FULL, 2.6), aspect="auto", kind="structure",
        alt="Left, a small cube out of wüstite with iron and oxide ions in turn on its eight corners and nothing in its middle. Right, the four corners of iron are empty, and an iron ion with three charges sits in the middle of the cube between the four oxide ions.")
def four(c):
    page(c, FULL, 2.6)
    fe = ((0, 0, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1))
    ox = ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1))
    for m, gap, rows in ((2.6, False, ("perfect", "the middle is a hole")), (7.4, True, ("a cluster", "one Fe$^{3+}$ in the hole"))):
        v = Scene(c, (m, 3.75), 2.5, 24, 14)
        rods = [(p, q, "#9CA3AF", 1.0) for p, q in EDGES]
        ions = [(p, "0Fe2+" if gap else "Fe2+") for p in fe] + [(p, "O2-") for p in ox]
        if gap:
            rods += [((.5, .5, .5), p, OTHER, 2.2) for p in ox]
            ions.append(((.5, .5, .5), "Fe3+"))
        space(c, v, ions, 0.92, rods)
        words(c, m, 1.05, rows[0])
        words(c, m, 0.55, rows[1], colour="mutedtext")
    for k, (a, b) in enumerate((("4 empty places", "$-8$"), ("1 Fe$^{3+}$ in a hole", "$+3$"))):
        words(c, 9.85, 5.0 - 0.7 * k, a, "right")
        words(c, 13.2, 5.0 - 0.7 * k, b, "left")
    c.segment((9.85, 3.92), (13.2, 3.92), color="ink", width=0.9)
    words(c, 9.85, 3.5, "the cluster", "right")
    words(c, 13.2, 3.5, "$-5$", "left")
    lines(c, 9.85, 2.75, ("five Fe$^{3+}$ on places", "make up for it"), "right", "mutedtext")


@figure("m2-10-planes-that-shift", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Left, a net of squares that share all their corners, five columns and four rows. Right, the same net, but the right block is shifted along a plane by half a square to the left and up. Along the plane squares share an edge, and each row has lost one oxide ion.")
def shift(c):
    page(c, FULL, 2.55)
    s = 1.02
    for x0, y0, split in ((0.95, 1.55, 9), (7.55, 1.4, 2)):
        seen, mids = set(), []
        for i in range(5):
            for j in range(4):
                a, b = (i - 0.5, j + 0.5) if i > split else (i, j)
                mids.append((a, b, i))
        for a, b, i in mids:
            ink = BLUE if i <= split else TEAL
            pts = [(a - .5, b), (a, b - .5), (a + .5, b), (a, b + .5)]
            c.polygon([(x0 + s * p, y0 + s * q) for p, q in pts], fill=tint(ink, 0.78), color=ink, width=1.1)
            seen |= set(pts)
        for a, b, _ in mids:
            c.circle((x0 + s * a, y0 + s * b), 0.12, fill=tint(POS, 0.3), color=POS, width=0.8)
        for p, q in seen:
            c.circle((x0 + s * p, y0 + s * q), 0.13, fill=tint(NEG, 0.7), color=NEG, width=0.9)
        if split < 9:
            c.path([(x0 + s * (split + d), y0 + s * e) for e, d in [(j / 2, 0.0 if j % 2 else 0.5) for j in range(8)]], color=WRONG, width=2.6)
    words(c, 0.95 + 2 * s, 0.45, "each square shares its corners")
    words(c, 7.55 + 1.8 * s, 0.45, "along the red line they share edges")


@figure("m2-10-one-phase-or-two", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Edge against the share of the guest. From 0 to 0.3 the edge rises along a straight line. Beyond 0.3 it stays the same, and a second edge appears at the top, which also stays the same up to 0.8. Beyond 0.8 only the upper line is left, and it rises again.")
def phase(c):
    page(c, FULL, 2.6)
    at = plot(c, 1.55, 1.3, 7.6, 4.5, (0, 1), (497, 563), (0, 0.3, 0.8, 1), (500, 520, 540, 560), "share of the guest in the whole sample", "edge in pm", xwords=["0", "0.3", "0.8", "1"])
    f = lambda x: 500 + 60 * x
    for a, b, ink in ((0, 0.3, TEAL), (0.8, 1, AMBER)):
        curve(c, at, f, a, b, ink, 2.4)
    c.segment(at(0.3, f(0.3)), at(0.8, f(0.3)), color=TEAL, width=2.4)
    c.segment(at(0.3, f(0.8)), at(0.8, f(0.8)), color=AMBER, width=2.4)
    for x in (0.3, 0.8):
        c.segment(at(x, 497), at(x, 563), color="#9CA3AF", width=0.8, dash="dashed")
    for x, t in ((0.15, "one"), (0.55, "two crystals"), (0.9, "one")):
        words(c, *at(x, 531), t)
    lines(c, 9.6, 5.1, ("In the middle the edges", "stay. Only the amounts", "of the two crystals", "change."), "right")
    note(c, 13.35, 0.45, "model")


@figure("m2-10-problem-loss-of-mass", size=(WIDE, 2.4), aspect="auto", kind="graph",
        alt="A mass against time. It stays at 250.0 milligrams, falls while the gas around the sample has little oxygen, and stays at 249.0 milligrams.")
def loss(c):
    page(c, WIDE, 2.4)
    at = plot(c, 1.7, 1.25, 7.0, 3.85, (0, 60), (248.6, 250.4), (0, 20, 40, 60), (249.0, 249.5, 250.0), "time in minutes", "mass in mg", ywords=["249.0", "249.5", "250.0"])
    c.segment(at(0, 250), at(15, 250), color=TEAL, width=2.2)
    curve(c, at, lambda t: 249 + (math.exp(-(t - 15) / 6) - math.exp(-45 / 6)) / (1 - math.exp(-45 / 6)), 15, 60, TEAL, 2.2)
    c.segment(at(15, 248.6), at(15, 250.4), color=GREY, width=0.8, dash="dashed")
    words(c, *at(16.5, 250.2), "less oxygen in the gas", "right", "mutedtext")


@figure("m2-10-summary-not-whole", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="Six panels. A layer with an empty place and the formula with x. The sum of charges, minus two and two times plus one. Two lines of density with points at the lower one. The line of slope one sixth on log paper. A mixed layer with an edge between two others. A layer with empty places in a regular pattern.")
def summary(c):
    page(c, FULL, 3.6)
    heads = (("a formula with $x$", "Fe$_{1-x}$O has empty places"), ("charge", "two Fe$^{3+}$ for one empty place"), ("density", "it says which fault it is"), ("air", "$\\times\\,64$ in pressure, $\\times\\,2$ in places"), ("one ion for another", "the edge follows the mixture"), ("order", "empty places make a pattern"))
    s = 0.48
    for k, (a, b) in enumerate(heads):
        x, y = 0.3 + 4.5 * (k % 3), 4.75 - 4.55 * (k // 3)
        m = x + 2.1
        words(c, m, y + 4.0, a)
        words(c, m, y + 0.25, b, size="footnotesize")
        if k == 0:
            three = ((1, 3), (4, 4), (4, 0), (6, 2))
            at = layer(c, m - 3 * s, y + 1.05, 7, 6, s, "Fe2+", "O2-", faults={(2, 2): None, (5, 3): None}, skip=three, sign=False)
            for p in three:
                ion(c, *at(*p), "Fe3+", s, sign=False)
        elif k == 1:
            empty(c, m - 1.2, y + 2.2, "Fe2+", 1.25, 1.8)
            words(c, m - 1.2, y + 2.2, "$-2$")
            for q in (2.85, 1.55):
                ion(c, m + 1.0, y + q, "Fe3+", 1.25, sign=False)
                words(c, m + 1.0, y + q, "$+1$")
        elif k == 2:
            at = plot(c, x + 0.35, y + 1.0, 3.6, 2.5, (0, 0.105), (5.5, 6.3), (), (), "", "")
            curve(c, at, lambda t: added(t, edge(t)), 0, 0.1, AMBER, 2.0)
            curve(c, at, lambda t: gaps(t, edge(t)), 0, 0.1, TEAL, 2.0)
            for t, _, d in WUESTITE:
                dot(c, at(t, d), "ink", 0.08)
        elif k == 3:
            at = plot(c, x + 0.35, y + 1.0, 3.6, 2.5, (-10, -2), (-4, -2), (), (), "", "")
            curve(c, at, lambda t: -3 + (t + 6) / 6, -10, -2, POS, 2.2)
            u, v = -8.4, -8.4 + math.log10(64)
            f = lambda t: -3 + (t + 6) / 6
            c.path([at(u, f(u)), at(v, f(u)), at(v, f(v))], color="ink", width=1.0)
            for t in (u, v):
                dot(c, at(t, f(t)), POS, 0.09)
        elif k == 4:
            layer(c, m - 3 * s, y + 1.05, 7, 6, s, faults=dict.fromkeys(((1, 1), (3, 5), (4, 2), (6, 4), (0, 4), (2, 2), (3, 3), (5, 1)), "K+"))
        else:
            layer(c, m - 3 * s, y + 1.05, 7, 6, s, "Fe2+", "O2-", faults=dict.fromkeys(((1, 1), (5, 1), (3, 3), (1, 5), (5, 5))), sign=False)

"""I3, Chapter 4, Section 3: how many atoms hold. fig:hap-eta-counter, fig:hap-gallery, fig:hap-atoms-electrons, fig:hap-half-sandwich,
fig:hap-ring-bonds, fig:hap-two-rings, fig:hap-check-eta."""

import math

from _i3 import CARBON, GIFT, METAL, SHORE, bold, ce, gift, page, panel, say, wide
from _i3_complex import Mol, draw, laid
from _i3_held import FREE_BENZENE, RADIUS, TURNS, chain, chromium_benzene, corners, held, skeleton

from chb.figlib import FULL, figure, tint

COLOURS = "real"


@figure("i3-04-eta-as-a-counter", size=(FULL, 2.2), aspect="auto", kind="molecule-3d",
        alt="The same ring of five carbon atoms on a metal three times. Left one atom has a line to the metal, eta one. In the middle three atoms, eta three. Right all "
            "five, eta five.")
def counter(c):
    page(c, FULL, 2.2)
    for k, (eta, words) in enumerate(((1, "one finger"), (3, "three fingers"), (5, "five fingers"))):
        x = 2.25 + 4.48 * k
        panel(c, x - 2.15, 0.1, x + 2.15, 5.45)
        at = draw(c, (x - (0.75 if eta == 1 else 0), 1.75), held(eta, lean=36), {1: 75, 3: 30, 5: 20}[eta], 16, 0.92, letters=("M",))
        for j in {1: (0,), 3: (0, 1, 4), 5: range(5)}[eta]:
            c.circle(at[1 + j], 0.12, fill=GIFT, color=GIFT, width=0.8)
        say(c, x - 1.75, 5.0, rf"$\eta^{eta}$", size="normalsize")
        say(c, x, 0.55, words)


@figure("i3-04-gallery-of-eta", size=(FULL, 1.85), aspect="auto", kind="structure",
        alt="Five skeletons from above: allyl, a chain of three, eta three. Butadiene, a chain of four, eta four. The ring of five, eta five. Benzene, eta six. The ring of "
            "eight, eta eight. All atoms have a dot, and the lines between them are thick.")
def gallery(c):
    page(c, FULL, 1.85)
    for k, (n, name) in enumerate(((3, "allyl"), (4, "butadiene"), (5, "the ring Cp"), (6, "benzene"), (8, "ring of eight"))):
        x = 1.35 + 2.69 * k
        panel(c, x - 1.28, 0.1, x + 1.28, 4.55)
        pts = chain(n, x, 2.75, 0.85) if n < 5 else corners(n, x, 2.75, {5: 0.78, 6: 0.84, 8: 0.98}[n], 90 if n < 8 else 112.5)
        skeleton(c, pts, n > 4, range(n))
        say(c, x, 4.15, rf"$\eta^{n}$", size="normalsize")
        say(c, x, 1.1, name)
        say(c, x, 0.55, f"$\\mathrm{{C_{n}H_{ {3: 5, 4: 6}.get(n, n)}}}$", color="mutedtext")


@figure("i3-04-atoms-and-electrons", size=(FULL, 2.65), aspect="auto", kind="drawing",
        alt="A table with seven rows. Atoms that hold, electrons with neutral pieces, electrons with ions. Eta one: 1, 1, 2. Eta two: 2, 2, 2. Eta three: 3, 3, 4. "
            "Eta four: 4, 4, 4. Eta five: 5, 5, 6. Eta six: 6, 6, 6. Eta eight: 8, 8, 10.")
def table(c):
    page(c, FULL, 2.65)
    say(c, 0.2, 6.35, bold("neighbour"), pos="right")
    say(c, 4.05, 6.35, bold("atoms that hold"), pos="right")
    say(c, 7.05, 6.35, bold("neutral pieces"), pos="right")
    say(c, 10.25, 6.35, bold("ions"), pos="right")
    rows = ((1, 2, "a plain group"), (2, 2, "ethene"), (3, 4, "allyl"), (4, 4, "butadiene"), (5, 6, "Cp"), (6, 6, "benzene"), (8, 10, "ring of eight"))
    for k, (n, ions, name) in enumerate(rows):
        y = 5.6 - 0.83 * k
        if ions != n:
            c.rounded_rect(0.1, y - 0.37, 13.36, y + 0.37, 0.06, color=None, fill=tint(GIFT, 0.92))
        say(c, 0.2, y, rf"$\eta^{n}$", pos="right")
        say(c, 0.95, y, name, pos="right")
        say(c, 4.05, y, f"${n}$", pos="right")
        for j in range(n):
            c.circle((4.6 + 0.24 * j, y), 0.09, fill=tint(CARBON, 0.62), color=CARBON, width=1.0)
        say(c, 7.05, y, f"${n}$", pos="right")
        gift(c, 7.6, y, n)
        say(c, 10.25, y, f"${ions}$", pos="right")
        gift(c, 10.85, y, ions)
        c.segment((0.1, y + 0.415), (13.36, y + 0.415), color="light" if k else SHORE, width=0.7)
    assert wide(10) < 2.4


def chromium():
    """The chromium complex with the ring above."""
    m = chromium_benzene()
    p = [w for _, w in m[0]]
    mid = tuple(sum(p[k][i] for k in range(1, 7)) / 6 for i in range(3))
    return laid(m, (0, 0, 0), (0, 1, 0), mid)


@figure("i3-04-half-a-sandwich", size=(FULL, 2.45), aspect="auto", kind="molecule-3d",
        alt="A molecule from a crystal. A flat ring of six carbon atoms with its hydrogen atoms lies above a chromium atom. Below the metal are three carbon monoxide. "
            "The middle of the ring is 173 pm above the metal.")
def half(c):
    page(c, FULL, 2.45)
    m = chromium()
    k, o = 0.98, (4.9, 3.2)
    draw(c, o, m, 24, 13, k)
    top = o[1] + k * 1.73 * math.cos(math.radians(13))
    c.segment((7.6, o[1]), (8.5, o[1]), color="light", width=0.9)
    c.segment((7.6, top), (8.5, top), color="light", width=0.9)
    mid = (o[1] + top) / 2
    c.arrow((8.2, mid), (8.2, top), color="ink", width=1.1)
    c.arrow((8.2, mid), (8.2, o[1]), color="ink", width=1.1)
    say(c, 8.45, mid, "173 pm from the metal", pos="right")
    say(c, 8.45, mid - 0.45, "to the middle of the ring", pos="right")
    say(c, 8.45, 5.7, "this face is open", pos="right", color="mutedtext")
    say(c, 8.45, 1.6, "three carbon monoxide", pos="right", color="mutedtext")


@figure("i3-04-ring-bonds-in-turn", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Six points for the bonds of the held ring, one after the other: 140.4, 141.9, 140.5, 142.3, 140.5, 141.9 pm. Long and short take turns. All lie above the "
            "line of free benzene at 139.7.")
def turns(c):
    page(c, FULL, 2.4)
    y = lambda d: 1.75 + 1.2 * (d - 139.5)
    x = lambda k: 2.6 + 1.55 * k
    for d in (140, 141, 142):
        c.segment((1.6, y(d)), (11.4, y(d)), color="light", width=0.7)
        say(c, 1.4, y(d), f"${d}$", pos="left", size="footnotesize")
    say(c, 0.2, 5.75, "length of the bond, pm", pos="right")
    c.segment((1.6, y(139.5)), (11.4, y(139.5)), color="ink", width=0.9)
    c.segment((1.6, y(FREE_BENZENE)), (11.4, y(FREE_BENZENE)), color=METAL, width=1.4, dash="dashed")
    say(c, 11.55, y(FREE_BENZENE) + 0.22, "free benzene", pos="right", size="footnotesize")
    say(c, 11.55, y(FREE_BENZENE) - 0.2, "139.7", pos="right", size="footnotesize")
    c.path([(x(k), y(d)) for k, d in enumerate(TURNS)], color="light", width=1.2)
    for k, d in enumerate(TURNS):
        long = d > 141
        c.circle((x(k), y(d)), 0.12, fill=GIFT if long else "white", color=GIFT, width=1.4)
        say(c, x(k), y(d) + (0.36 if long else -0.33), f"${d}$")
        say(c, x(k), 1.4, f"bond {k + 1}", size="footnotesize")
        say(c, x(k), 0.98, "over a CO" if long else "over a gap", size="footnotesize", color=GIFT if long else "mutedtext")
    say(c, x(2.5), 0.4, "the six bonds in turn, once round the ring")


def two_rings():
    """Iron with a flat ring above, two carbon monoxide, and a ring that holds with one corner."""
    m = Mol().atom("Fe", (0, 0, 0))
    first = len(m.atoms)
    for k in range(5):
        a = math.radians(72 * k + 20)
        m.atom("C", (RADIUS * math.cos(a), RADIUS * math.sin(a), 1.72), 0)
    m.bonds += [(first + k, first + (k + 1) % 5) for k in range(5)]
    down = math.radians(-32)
    way = lambda a: (math.cos(down) * math.cos(math.radians(a)), math.cos(down) * math.sin(math.radians(a)), math.sin(down))
    m.carbonyl(0, way(-30), 1.76).carbonyl(0, way(210), 1.76)
    w = way(90)
    p = tuple(2.1 * u for u in w)
    out = (0.0, math.cos(math.radians(18)), math.sin(math.radians(18)))
    side = (1.0, 0.0, 0.0)
    first = len(m.atoms)
    for k in range(5):
        a = math.radians(72 * k)
        u, v = RADIUS * (1 - math.cos(a)), RADIUS * math.sin(a)
        m.atom("C", tuple(q + u * s + v * t for q, s, t in zip(p, out, side, strict=True)), *([0] if k == 0 else []))
    m.bonds += [(first + k, first + (k + 1) % 5) for k in range(5)]
    return m


@figure("i3-04-one-metal-two-rings", size=(FULL, 2.3), aspect="auto", kind="molecule-3d",
        alt="An iron atom with two carbon monoxide and two rings of five. The ring above lies flat, and all five atoms have a line to the iron. The ring on the right has "
            "one line, from one corner.")
def rings(c):
    page(c, FULL, 2.3)
    o = (5.1, 2.7)
    draw(c, o, two_rings(), -25, 17, 0.98)
    say(c, 7.2, 4.9, r"$\eta^5$: five atoms hold", pos="right")
    say(c, 9.35, 2.6, r"$\eta^1$: one atom holds", pos="right")
    say(c, 9.35, 2.1, "two double bonds hang free", pos="right", color="mutedtext")
    say(c, 9.35, 0.9, "$8 + 5 + 1 + 4 = 18$", pos="right")


CARDS = ((3, False, "A", ce("(C3H5)Mn(CO)4"), "a chain of three"), (4, False, "B", ce("(C4H6)Fe(CO)3"), "a chain of four"),
         (7, True, "C", ce("(C7H8)Mo(CO)3"), "a ring of seven"), (3, False, "D", ce("CpFe(CO)2(C3H5)"), "a chain of three"))


@figure("i3-04-check-give-eta", size=(FULL, 1.95), aspect="auto", kind="structure",
        alt="Four cards. A: a chain of three carbon atoms with manganese and four carbon monoxide. B: a chain of four with iron and three. C: a ring of seven with one corner "
            "CH2, with molybdenum and three. D: a chain of three with iron, one Cp and two.")
def give(c):
    page(c, FULL, 1.95)
    for k, (n, closed, word, f, note) in enumerate(CARDS):
        x = 1.72 + 3.34 * k
        panel(c, x - 1.6, 0.1, x + 1.6, 4.8)
        say(c, x - 1.35, 4.42, bold(word), pos="right")
        say(c, x, 3.75, f)
        pts = corners(7, x, 2.2, 0.82, -90) if closed else chain(n, x, 2.2, 0.8)
        skeleton(c, pts, closed, every=0.1)
        if closed:
            say(c, x, pts[0][1] + 0.36, r"$\mathrm{CH_2}$", size="footnotesize")
        say(c, x, 0.95, note)
        say(c, x, 0.48, "Cp holds with five" if word == "D" else r"how many atoms hold?", size="footnotesize", color="mutedtext")

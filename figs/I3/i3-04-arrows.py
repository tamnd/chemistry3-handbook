"""I3, Chapter 4, Section 2: giving, taking, and the scale between two drawings. fig:hap-alkene-gives, fig:hap-alkene-takes, fig:hap-scale,
fig:hap-slide, fig:hap-alkyne-bends, fig:hap-distance, fig:hap-check-end."""

import math

from _i3 import CARBON, EMPTY, GIFT, HYDROGEN, METAL, bold, curl, page, panel, say
from _i3_complex import Mol, add, draw, laid
from _i3_held import CYCLOPROPANE, ETHANE, FREE_ETHENE, ON_NICKEL, ON_PLATINUM, alkyne_platinum, ball, bond

from chb.figlib import FULL, figure, tint

COLOURS = "real"


def drop(c, o, angle, long, wide, fill, hue, dash="solid", width=1.2):
    """A lobe that begins at o and points along angle."""
    u = (math.cos(math.radians(angle)), math.sin(math.radians(angle)))
    pts = []
    for k in range(49):
        t = 2 * math.pi * k / 48
        s = (1 - math.cos(t)) / 2
        pts.append((long * s, wide / 2 * math.sin(t) * (0.25 + 0.75 * s) * 1.25))
    c.polygon([(o[0] + a * u[0] - b * u[1], o[1] + a * u[1] + b * u[0]) for a, b in pts], fill=fill, color=hue, width=width, dash=dash)


def bean(c, x, y0, y1, side, fill, hue):
    """One half of the full cloud: along the bond from y0 to y1, on one side of it."""
    pts, m, h = [], (y0 + y1) / 2, (y1 - y0) / 2
    for k in range(33):
        t = math.pi * k / 32
        pts.append((x + side * (0.1 + 0.95 * math.sin(t) ** 0.8), m - 1.2 * h * math.cos(t)))
    c.polygon(pts, fill=fill, color=hue, width=1.2)


def upper_and_lower(c, x, y, h):
    """The two carbon atoms of an upright ethene, seen from the side, with the bond on the line."""
    bond(c, (x, y - h), (x, y + h), width=2.0)
    for s in (-1, 1):
        ball(c, x, y + s * h, "C", 0.26)


@figure("i3-04-alkene-gives", size=(FULL, 2.4), aspect="auto", kind="orbital",
        alt="Seen from the side. Right the two carbon atoms of ethene, one above the other, with a full cloud on both sides of their line. Left platinum with an empty "
            "cloud, drawn dashed, that points at the middle. An arrow goes from the full cloud to the empty one.")
def gives(c):
    page(c, FULL, 2.4)
    y, h = 3.2, 0.95
    m, e = (2.9, y), 7.6
    c.segment(m, (e, y), color="light", width=0.9, dash="dashed")
    drop(c, m, 180, 1.3, 0.8, "white", EMPTY, "dashed")
    drop(c, m, 0, 3.6, 1.7, "white", EMPTY, "dashed")
    for side in (-1, 1):
        bean(c, e, y - h, y + h, side, tint(GIFT, 0.62), GIFT)
    upper_and_lower(c, e, y, h)
    ball(c, *m, "Pt", 0.42)
    curl(c, (6.5, 4.4), (4.3, 4.4), -0.28, GIFT, 2.0)
    say(c, 5.5, 5.35, "a part of the pair goes over", color=GIFT)
    say(c, 4.3, 1.55, "empty cloud", color=EMPTY)
    say(c, 9.0, 4.0, "the full cloud of the double bond:", pos="right")
    say(c, 9.0, 3.5, "thickest beside the middle", pos="right")
    say(c, 9.0, 2.75, "the bond on the line", pos="right", color="mutedtext")
    say(c, 9.0, 2.3, "stays with the carbon atoms", pos="right", color="mutedtext")
    say(c, 6.73, 0.5, "platinum points at the middle, and no atom is there")


@figure("i3-04-alkene-takes", size=(FULL, 2.5), aspect="auto", kind="orbital",
        alt="Seen from the side. Left platinum with a full d cloud of four lobes, shaded and white in turn. Right ethene with an empty cloud of four lobes, two at each "
            "carbon atom. A dashed line cuts both clouds in the middle. Above it shaded meets shaded, below it white meets white.")
def takes(c):
    page(c, FULL, 2.5)
    y, h = 3.35, 0.95
    m, e = (4.0, y), 7.3
    grey, blue = tint(METAL, 0.45), tint(EMPTY, 0.55)
    for a, f in ((38, grey), (-38, "white"), (142, "white"), (218, grey)):
        drop(c, m, a, 2.35, 1.15, f, METAL)
    for s in (1, -1):
        for side in (-1, 1):
            lean = 90 + side * s * -68 if s > 0 else -90 + side * 68
            drop(c, (e, y + s * h), lean if s < 0 else 90 - side * 68, 1.55, 0.95, blue if side * s < 0 else "white", EMPTY, "dashed")
    c.segment((1.2, y), (9.3, y), color="ink", width=1.1, dash="dashed")
    upper_and_lower(c, e, y, h)
    ball(c, *m, "Pt", 0.4)
    curl(c, (5.5, 5.15), (6.6, 5.3), 0.28, METAL, 2.0)
    say(c, 5.2, 5.95, "a part of a pair goes back", color=METAL)
    say(c, 9.45, y, "the cut goes through both", pos="right")
    say(c, 9.45, 5.0, "above: shaded on shaded", pos="right")
    say(c, 9.45, 1.75, "below: white on white", pos="right")
    say(c, 3.2, 0.85, "full d cloud", color=METAL)
    say(c, 7.6, 0.85, "empty cloud of ethene", color=EMPTY)
    say(c, 6.73, 0.3, "shaded and white mark the two signs", color="mutedtext", size="footnotesize")


def held_alkene(c, x, y, s, k=0.0155, long=0.85):
    """The metal below and the two carbon atoms above it. s runs from 0, the held alkene, to 1, the ring of three. Lengths are drawn k cm for 1 pm."""
    d = FREE_ETHENE + s * (CYCLOPROPANE - FREE_ETHENE)
    a, up = k * d / 2, 1.75
    p, q = (x - a, y + up), (x + a, y + up)
    lean = math.radians(30 * s)                                         # in a ring of three with equal sides the groups lean by 30 degrees
    for (u, v), t in ((p, -1), (q, 1)):
        for wide in (-1, 1):
            e = (u + t * long * math.cos(lean), v + long * math.sin(lean) + 0.2 * wide)
            bond(c, (u, v), e, width=1.3)
            c.circle(e, 0.14, fill=tint(HYDROGEN, 0.7), color=HYDROGEN, width=0.9)
    if s < 1:
        c.segment((x, y), (x, y + up - 0.14), color=GIFT, width=2.0 if s == 0 else 1.4, dash="dashed" if s else "solid")
    if s > 0:
        for e in (p, q):
            bond(c, (x, y), e, width=2.0, dash="solid" if s == 1 else "dashed", colour=METAL)
    bond(c, p, q, 1, width=1.9)
    if s < 1:
        c.segment((p[0], p[1] - 0.13), (q[0], q[1] - 0.13), color=CARBON, width=1.9, dash="dashed" if s else "solid")
    for e in (p, q):
        c.circle(e, 0.2, fill=tint(CARBON, 0.62), color=CARBON, width=1.1)
    ball(c, x, y, "M", 0.34)
    return d


@figure("i3-04-scale-from-alkene-to-ring", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="Left a metal under the middle of a double bond, with the hydrogen atoms in line. Right a metal with a bond to each of two carbon atoms, a ring of three, with "
            "the hydrogen atoms bent up. Between them an arrow with two ends.")
def scale(c):
    page(c, FULL, 2.3)
    for x, s, title, a, b in ((2.75, 0.0, "a held alkene", "C to C: a double bond, 134 pm", "hydrogen in one plane with carbon"),
                              (10.7, 1.0, "a ring of three", "C to C: a single bond", "hydrogen bent away from the metal")):
        panel(c, x - 2.65, 0.1, x + 2.65, 5.7, title)
        held_alkene(c, x, 1.9, s)
        say(c, x, 1.12, a)
        say(c, x, 0.6, b, size="footnotesize", color="mutedtext")
    c.arrow((6.7, 3.2), (7.85, 3.2), color="ink", width=1.5)
    c.arrow((6.75, 3.2), (5.6, 3.2), color="ink", width=1.5)
    say(c, 6.73, 3.75, "real complexes")
    say(c, 6.73, 2.65, "somewhere here")


@figure("i3-04-slide-between-two-drawings", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="Three positions of a slider. At 0 the C to C distance is 133.9 pm and the hydrogen atoms lie in line. In the middle it is 142.0 pm. At the end it is 150.1 pm, "
            "a ring of three with bent hydrogen atoms.")
def slide(c):
    page(c, FULL, 2.3)
    a, b = 2.3, 11.15
    c.rounded_rect(a, 0.92, b, 1.06, 0.06, color=METAL, width=0.8, fill=tint(METAL, 0.85))
    for s in (0.0, 0.5, 1.0):
        x = a + s * (b - a)
        d = held_alkene(c, x, 2.55, s)
        say(c, x, 5.45, f"{d:.1f} pm")
        c.circle((x, 0.99), 0.17, fill="white" if s != 0.5 else GIFT, color=GIFT, width=1.4)
        say(c, x, 0.45, ("the metal shares little", "half way", "the metal shares much")[round(2 * s)])


@figure("i3-04-alkyne-that-bends", size=(FULL, 2.7), aspect="auto", kind="molecule-3d",
        alt="Above an alkyne on platinum, from a crystal. The chain of four carbon atoms bends away from the metal, with 163.7 and 161.5 degrees at the two atoms of the "
            "triple bond. Below a free alkyne with its four carbon atoms in one line.")
def bends(c):
    page(c, FULL, 2.7)
    mol = alkyne_platinum()
    p = [w for _, w in mol[0]]
    mid = tuple((u + v) / 2 for u, v in zip(p[4], p[5], strict=True))
    m = laid(mol, (0, 0, 0), add(p[5], p[4], -1), mid)
    at = draw(c, (5.6, 3.35), m, 14, 25, 0.8, letters=("Cl",))
    for k, words, s in ((4, r"$163.7^\circ$", -1), (5, r"$161.5^\circ$", 1)):
        say(c, at[k][0] + 0.22 * s, at[k][1] + 0.45 * s, words, size="footnotesize", pos="center" if s > 0 else "left")
    say(c, 9.3, 4.6, "held by platinum:", pos="right")
    say(c, 9.3, 4.1, "both ends bend away", pos="right")
    say(c, 9.3, 3.6, "from the metal", pos="right")
    free = Mol()
    for y in (-2.07, -0.6, 0.6, 2.07):
        free.atom("C", (0, y, 0), *([len(free.atoms) - 1] if free.atoms else []))
    c.segment((3.3, 0.6), (7.9, 0.6), color="light", width=0.9, dash="dashed")
    draw(c, (5.6, 0.6), free, 0, 0, 0.8)
    for t in (-0.11, 0.11):
        c.segment((5.6 - 0.23, 0.6 + t), (5.6 + 0.23, 0.6 + t), color=CARBON, width=1.3)
    say(c, 9.3, 0.95, "free: four atoms", pos="right")
    say(c, 9.3, 0.45, r"in one line, $180^\circ$", pos="right")


@figure("i3-04-distance-with-its-doubt", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Five rows on a scale from 132 to 156 pm. Free ethene 133.9. Ethene on platinum 139.3 with a bar of 1.7 to each side. Ethene on nickel 141.4 with a bar of 2.0. "
            "Cyclopropane 150.1. Ethane 153.6. The two bars overlap.")
def distance(c):
    page(c, FULL, 2.5)
    x = lambda d: 4.4 + 0.36 * (d - 132)
    for d in range(132, 157, 4):
        c.segment((x(d), 1.05), (x(d), 6.1), color="light", width=0.7)
        say(c, x(d), 0.75, f"${d}$", size="footnotesize")
    c.segment((x(132), 1.05), (x(156), 1.05), color="ink", width=0.9)
    say(c, x(144), 0.3, "distance from carbon to carbon, pm")
    rows = (("free ethene", FREE_ETHENE, 0, CARBON), ("ethene on platinum(II)", *ON_PLATINUM, GIFT), ("ethene on nickel(0)", *ON_NICKEL, GIFT),
            ("cyclopropane, a ring", CYCLOPROPANE, 0, CARBON), ("ethane, a single bond", ETHANE, 0, CARBON))
    low, high = ON_NICKEL[0] - ON_NICKEL[1], ON_PLATINUM[0] + ON_PLATINUM[1]
    y = lambda k: 5.65 - 0.95 * k
    c.polygon([(x(low), y(2) - 0.3), (x(high), y(2) - 0.3), (x(high), y(1) + 0.3), (x(low), y(1) + 0.3)], fill=tint(GIFT, 0.88), color=None, width=0)
    for k, (words, d, e, hue) in enumerate(rows):
        say(c, 4.1, y(k), words, pos="left")
        if e:
            c.segment((x(d - e), y(k)), (x(d + e), y(k)), color=hue, width=1.6)
            for t in (-1, 1):
                c.segment((x(d + t * e), y(k) - 0.14), (x(d + t * e), y(k) + 0.14), color=hue, width=1.4)
        c.circle((x(d), y(k)), 0.1, fill=hue, color=hue, width=1.0)
        right = d < 150
        say(c, x(d + e) + (0.2 if right else -0.2), y(k), rf"${d}" + (rf" \pm {e}$" if e else "$"), pos="right" if right else "left")
    say(c, x(146.8), (y(1) + y(2)) / 2, "where both bars reach", pos="right", size="footnotesize", color=GIFT)


@figure("i3-04-check-which-end", size=(FULL, 2.2), aspect="auto", kind="structure",
        alt="Three held molecules without names. A: ethene with 136 pm, its hydrogen atoms bent a little. B: ethene with 147 pm, its hydrogen atoms bent much. C: an alkyne "
            "with an angle of 147 degrees at its carbon atoms.")
def which(c):
    page(c, FULL, 2.2)
    for k, (word, s, words) in enumerate((("A", 0.13, "C to C: 136 pm"), ("B", 0.81, "C to C: 147 pm"), ("C", None, r"angle: $147^\circ$"))):
        x = 2.25 + 4.48 * k
        panel(c, x - 2.15, 0.1, x + 2.15, 5.45)
        say(c, x - 1.85, 5.08, bold(word))
        y = 1.6
        if s is None:
            p, q, lean = (x - 0.62, y + 1.75), (x + 0.62, y + 1.75), math.radians(180 - 147)
            for (u, v), t in ((p, -1), (q, 1)):
                e = (u + t * 1.05 * math.cos(lean), v + 1.05 * math.sin(lean))
                bond(c, (u, v), e, width=1.6)
                ball(c, *e, "R", 0.24)
            for e in (p, q):
                bond(c, (x, y), e, width=1.7, colour=METAL, dash="dashed")
            bond(c, p, q, 3, width=1.5, gap=0.09)
            for e in (p, q):
                c.circle(e, 0.2, fill=tint(CARBON, 0.62), color=CARBON, width=1.1)
            ball(c, x, y, "M", 0.34)
        else:
            held_alkene(c, x, y, s, 0.0125, 0.75)
        say(c, x, 0.8, words)
        say(c, x, 0.36, "hydrogen bent a little" if k == 0 else "hydrogen bent much" if k == 1 else "R: a group with carbon", size="footnotesize", color="mutedtext")

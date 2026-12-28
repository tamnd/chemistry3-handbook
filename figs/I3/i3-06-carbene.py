"""I3, Chapter 6, Section 5: a carbon atom with a free pair. fig:tol-carbene, fig:tol-bottle, fig:tol-umbrella, fig:tol-both, fig:tol-likeness,
fig:tol-check-leaves."""

import math

from _i3 import (
    CARBON,
    CHLORINE,
    EDGE,
    EMPTY,
    GIFT,
    NITROGEN,
    OTHER,
    PHOSPHINE,
    SHORE,
    bold,
    page,
    say,
)
from _i3_complex import draw, laid
from _i3_phosphines import cone, drop, on_metal, record
from chb.figlib import FULL, figure, tint

COLOURS = "real"


def five(o, r, turn=0.0):
    """The five corners of the ring: the carbon with the pair at the bottom, then nitrogen, two carbon atoms, nitrogen."""
    return [(o[0] + r * math.cos(math.radians(turn - 90 + 72 * k)), o[1] + r * math.sin(math.radians(turn - 90 + 72 * k))) for k in range(5)]


def atom(c, p, sign, hue, r=0.3):
    c.circle(p, r, fill=tint(hue, 0.7), color=hue, width=1.2)
    c.label(p, rf"\mathrm{{{sign}}}", pos="center", gap=0, size="footnotesize", tick=True)


@figure("i3-06-n-heterocyclic-carbene", size=(FULL, 2.75), aspect="auto", kind="structure",
        alt="Three views of an N-heterocyclic carbene. Left the ring of five with two nitrogen atoms and the pair on carbon. In the middle the same ring from the side: the pair "
            "points down in the plane, and an empty cloud stands across the plane, with a filled cloud on each nitrogen. Right a crystal, with carbon to nitrogen 135 picometres.")
def ring(c):
    page(c, FULL, 2.75)
    o = (2.2, 3.9)
    p = five(o, 1.0)
    for a, b in ((0, 1), (1, 2), (2, 3), (3, 4), (4, 0)):
        c.segment(p[a], p[b], color=EDGE, width=2.0)
    c.segment((p[2][0] - 0.08, p[2][1] - 0.17), (p[3][0] + 0.08, p[3][1] - 0.17), color=EDGE, width=1.6)
    for k, s in ((1, 1), (4, -1)):
        e = (p[k][0] + s * 0.85, p[k][1] - 0.28)
        c.segment(p[k], e, color=EDGE, width=2.0)
        say(c, e[0] + s * 0.22, e[1], "R")
    drop(c, (p[0][0], p[0][1] - 0.2), -90, 1.05, 0.62, fill=tint(GIFT, 0.65), color=GIFT, width=1.2)
    for s in (-0.1, 0.1):
        c.circle((p[0][0] + s, p[0][1] - 0.92), 0.055, fill=GIFT, color=GIFT)
    for k, w, hue in ((0, "C", CARBON), (1, "N", NITROGEN), (4, "N", NITROGEN)):
        atom(c, p[k], w, hue)
    say(c, 2.2, 6.5, bold("from above"))
    say(c, 2.2, 1.0, "the pair that it gives", color=GIFT)

    o = (6.9, 3.75)                                                    # the ring from the side: N, C, N in front
    n1, mid, n2 = (o[0] - 1.35, o[1] + 0.12), (o[0], o[1] - 0.2), (o[0] + 1.35, o[1] + 0.12)
    for q, hue, full in ((n1, NITROGEN, True), (n2, NITROGEN, True), (mid, EMPTY, False)):
        for d in (90, -90):
            if d == -90 and not full:
                continue
            kw = {"fill": tint(hue, 0.65), "color": hue, "width": 1.1} if full else {"fill": "white", "color": hue, "width": 1.3, "dash": "dashed"}
            drop(c, q, d, 1.45, 0.62, **kw)
    drop(c, mid, -90, 1.5, 0.62, fill="white", color=EMPTY, width=1.3, dash="dashed")
    drop(c, mid, -62, 1.75, 0.6, fill=tint(GIFT, 0.65), color=GIFT, width=1.2)
    c.segment(n1, mid, color=EDGE, width=2.0)
    c.segment(mid, n2, color=EDGE, width=2.0)
    for s in (-0.09, 0.09):
        c.circle((mid[0] + 0.6 + 0.75 * s, mid[1] - 1.18 + 0.5 * s), 0.055, fill=GIFT, color=GIFT)
    atom(c, n1, "N", NITROGEN)
    atom(c, n2, "N", NITROGEN)
    atom(c, mid, "C", CARBON)
    say(c, 6.9, 6.5, bold("from the front"))
    say(c, 6.9, 5.8, "empty cloud", color=EMPTY)
    say(c, 6.9, 1.0, "a pair on each N leans over", color=NITROGEN)

    mol, _ = record(2227473, hydrogen=False)
    two = [k for k, (kind, _) in enumerate(mol.atoms) if kind == "N"]
    a, b = (mol.atoms[k][1] for k in two)
    turned = laid((mol.atoms, mol.bonds), (0, 0, 0), [q - p for p, q in zip(a, b, strict=True)], [p + q for p, q in zip(a, b, strict=True)])
    ring_atoms = {0, *two} | {j if i in two else i for i, j in mol.bonds if (i in two) != (j in two)}
    inner = [k for k in ring_atoms if k == 0 or k in two or sum(1 for i, j in mol.bonds if k in (i, j) and {i, j} & ring_atoms - {k}) > 1]
    rest = [k for k in range(len(mol.atoms)) if k not in inner]
    draw(c, (11.2, 2.9), turned, 0, -8, 0.36, pale=rest)
    say(c, 11.2, 6.5, bold("in a crystal"))
    say(c, 11.2, 1.0, "C to N 135 pm, angle 105°")


@figure("i3-06-why-it-can-be-bottled", size=(FULL, 2.6), aspect="auto", kind="orbital",
        alt="Levels of two carbenes, as a sketch. In a plain carbene the level of the pair and the empty level lie close. With a nitrogen atom on each side the empty level goes up, "
            "because the pairs of nitrogen push it, and the level of the pair goes down, because nitrogen pulls. The gap is wide.")
def bottled(c):
    page(c, FULL, 2.6)
    c.arrow((0.5, 0.95), (0.5, 5.75), color="ink", width=1.1)
    say(c, 0.2, 6.15, "energy", pos="right")

    def bar(x, y, hue, n=0, w=1.2):
        c.segment((x - w / 2, y), (x + w / 2, y), color=hue, width=2.6)
        for s in (-0.12, 0.12)[:n]:
            up = 1 if s < 0 else -1
            c.arrow((x + s, y - 0.27 * up), (x + s, y + 0.3 * up), color=hue, width=1.3)
    bar(3.1, 3.55, EMPTY)
    bar(3.1, 2.65, GIFT, 2)
    bar(9.0, 4.9, EMPTY)
    bar(9.0, 2.0, GIFT, 2)
    bar(11.8, 2.75, NITROGEN, 2)
    c.segment((3.75, 3.55), (8.35, 4.9), color=SHORE, width=0.9, dash="dashed")
    c.segment((3.75, 2.65), (8.35, 2.0), color=SHORE, width=0.9, dash="dashed")
    c.segment((11.15, 2.75), (9.65, 4.9), color=SHORE, width=0.9, dash="dashed")
    say(c, 3.1, 6.15, bold("a plain carbene"))
    say(c, 9.0, 6.15, bold("between two N atoms"))
    say(c, 3.1, 3.98, "empty", color=EMPTY)
    say(c, 3.1, 2.1, "the pair", color=GIFT)
    say(c, 9.0, 5.33, "empty", color=EMPTY)
    say(c, 9.0, 1.45, "the pair", color=GIFT)
    say(c, 11.8, 2.2, "pairs of the two N", color=NITROGEN)
    say(c, 5.95, 4.75, "N gives: up", size="footnotesize")
    say(c, 5.95, 1.75, "N pulls: down", size="footnotesize")
    say(c, 6.7, 0.4, "A sketch. The heights are no data.", size="footnotesize")


def carbene_on_nickel():
    """Record 4100003 with nickel at zero and the ring upward."""
    mol, labels = record(4100003, hydrogen=False)
    m = [p for _, p in mol.atoms]
    out = laid((mol.atoms, mol.bonds), (0, 0, 0), [q - p for p, q in zip(m[5], m[6], strict=True)], m[1])
    return out, labels


@figure("i3-06-umbrella-against-cone", size=(FULL, 2.9), aspect="auto", kind="molecule-3d",
        alt="Left triphenylphosphine on nickel: its three rings open away from the metal as a cone. Right an N-heterocyclic carbene on nickel, from a crystal: a flat ring, and on "
            "each side a wall of carbon atoms that reaches down beside the metal, as an umbrella.")
def umbrella(c):
    page(c, FULL, 2.9)
    k = 0.52
    o = (3.5, 2.75)
    cone(c, o, (0, 0, 1), 72.5, 5.3, 20, 12, k, light=0.88)
    draw(c, o, on_metal("PPh3", "Ni", ways=[(math.sqrt(8) / 3 * math.cos(math.radians(a)), math.sqrt(8) / 3 * math.sin(math.radians(a)), -1 / 3) for a in (0, 120, 240)],
                        spin=15), 20, 12, k, letters=("Ni",))
    mol, _ = carbene_on_nickel()
    o = (10.0, 2.75)
    c.arc((o[0], o[1] + 1.1), 2.3, -18, 198, color=GIFT, width=1.4, dash="dashed")
    draw(c, o, mol, 8, 8, k, letters=("Ni",))
    say(c, 3.5, 6.95, bold("a cone"), color=PHOSPHINE)
    say(c, 10.0, 6.95, bold("an umbrella"), color=GIFT)
    say(c, 3.5, 0.85, "triphenylphosphine")
    say(c, 10.0, 0.85, "the carbene IMes")
    say(c, 3.5, 0.35, "the walls lean away from the metal", size="footnotesize")
    say(c, 10.0, 0.35, "two walls lean down, toward the metal", size="footnotesize")


@figure("i3-06-both-on-one-ruthenium", size=(FULL, 2.9), aspect="auto", kind="molecule-3d",
        alt="A ruthenium complex from a crystal at 100 kelvin. A carbene stands above the metal at 210.6 picometres and tricyclohexylphosphine below at 242.4 picometres. Two "
            "chlorine atoms lie left and right.")
def both(c):
    page(c, FULL, 2.9)
    mol, _ = record(4114645, hydrogen=False)
    kinds = [kind for kind, _ in mol.atoms]
    p = mol.atoms[kinds.index("P")][1]
    a, b = (mol.atoms[k][1] for k, kind in enumerate(kinds) if kind == "Cl")
    m = laid((mol.atoms, mol.bonds), (0, 0, 0), [t - s for s, t in zip(a, b, strict=True)], [-x for x in p])
    near = {j if i == 0 else i for i, j in m.bonds if 0 in (i, j)} | {0}
    n = {k for k, kind in enumerate(kinds) if kind == "N"}
    ring_atoms = near | n | {j if i in n else i for i, j in m.bonds if (i in n) != (j in n)}
    o, k = (6.3, 3.55), 0.5
    pale = [i for i in range(len(kinds)) if i not in ring_atoms]
    spot = draw(c, o, m, 48, 6, k, letters=("Ru", "P", "Cl"), pale=pale)
    top = next(i for i in near if kinds[i] == "C" and any({i, x} == {s, t} for x in n for s, t in m.bonds))
    low = kinds.index("P")
    for i, w, hue, y in ((top, "Ru to C 210.6 pm", GIFT, 4.9), (low, "Ru to P 242.4 pm", PHOSPHINE, 2.3)):
        say(c, 9.9, y, w, pos="right", color=hue)
        mid = ((spot[i][0] + o[0]) / 2 + 0.12, (spot[i][1] + o[1]) / 2)
        c.segment(mid, (9.8, y), color=hue, width=0.8, dash="dashed")
    say(c, 0.2, 5.6, "the carbene", pos="right", color=GIFT)
    say(c, 0.2, 1.4, r"the phosphine $\mathrm{PCy_3}$", pos="right", color=PHOSPHINE)
    say(c, 6.7, 0.02 + 0.2, "a crystal at 100 K, without its hydrogen atoms", size="footnotesize")


@figure("i3-06-phosphine-against-carbene", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="A table with three things that a phosphine and an N-heterocyclic carbene share: one pair to the metal, a count of two electrons, groups that a chemist can change. Then "
            "three differences: what they give, the shape of the wall, and what they lose or keep.")
def table_of_two(c):
    page(c, FULL, 2.55)
    c.rounded_rect(0.1, 4.35, 13.35, 6.35, 0.12, color=SHORE, width=1.0, fill=tint(SHORE, 0.93))
    say(c, 0.35, 5.98, bold("the same"), pos="right")
    for k, w in enumerate(("one pair for the metal, so two electrons in the count", "no charge: the oxidation number of the metal stays",
                           "groups that a chemist can choose")):
        say(c, 3.2, 5.98 - 0.52 * k, w, pos="right")
    say(c, 0.35, 3.85, bold("not the same"), pos="right")
    say(c, 3.2, 3.85, bold("phosphine"), pos="right", color=PHOSPHINE)
    say(c, 8.4, 3.85, bold("carbene"), pos="right", color=GIFT)
    for k, (w, a, b) in enumerate((("what it gives", "2056 to 2115 on the scale", "2050 to 2052: more, and all alike"),
                                   ("its wall", "a cone, away from the metal", "an umbrella, toward the metal"),
                                   ("its scale of size", "the cone angle", "the share of a sphere"))):
        y = 3.1 - 0.95 * k
        c.segment((0.1, y + 0.42), (13.35, y + 0.42), color="light", width=0.8)
        for x, t in ((0.35, w), (3.2, a), (8.4, b)):
            say(c, x, y - 0.05, t, pos="right")


@figure("i3-06-check-which-leaves", size=(FULL, 2.15), aspect="auto", kind="drawing",
        alt="A ruthenium atom with a carbene above and tricyclohexylphosphine below, two chlorine atoms and one more neighbour. Two dashed arrows with question marks lead away, "
            "one from the carbene and one from the phosphine.")
def leaves(c):
    page(c, FULL, 2.15)
    o = (6.0, 2.75)
    top, low = (6.0, 4.55), (6.0, 0.9)
    c.segment(o, top, color=EDGE, width=2.2)
    c.segment(o, low, color=EDGE, width=2.2)
    for e in ((4.2, 2.45), (7.8, 2.45)):
        c.segment(o, e, color=EDGE, width=2.0)
        c.circle(e, 0.34, fill=tint(CHLORINE, 0.7), color=CHLORINE, width=1.2)
        c.label(e, r"\mathrm{Cl}", pos="center", gap=0, size="footnotesize", tick=True)
    c.circle(o, 0.42, fill="#CBD5E1", color=EDGE, width=1.2)
    c.label(o, r"\mathrm{Ru}", pos="center", gap=0, size="footnotesize", tick=True)
    for e, w, hue in ((top, "carbene", GIFT), (low, r"$\mathrm{PCy_3}$", PHOSPHINE)):
        c.rounded_rect(e[0] - 0.95, e[1] - 0.36, e[0] + 0.95, e[1] + 0.36, 0.12, color=hue, width=1.3, fill=tint(hue, 0.85))
        say(c, e[0], e[1], w, color=hue)
        c.arrow((e[0] + 1.15, e[1]), (e[0] + 3.3, e[1]), color=OTHER, width=1.6, dash="dashed")
        say(c, e[0] + 3.7, e[1], bold("?"), color=OTHER)

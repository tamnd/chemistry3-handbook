"""F5, Chapter 11, Section 4: the walk, the bonds that are taken away, and the subtraction."""

from _f5_11 import (BAD, CAFFEINE, CHOLESTEROL, CHOSEN, FINE, GOOD, LOST, MENTHOL, NAPHTHALENE, RAW, STRUT, SUCROSE, Graph, beside, card, cross, layout, net, page,
                    put, ring, tags, tint)

from chb.figlib import FULL, figure, molecules, table

MOTH = Graph(NAPHTHALENE)
FLAT = layout(MOTH, molecules.structure("structures/naphthalene.yaml"))
COOL = Graph(MENTHOL)
LEAVES = layout(COOL, molecules.structure("structures/menthol.yaml"))
assert (len(MOTH.atoms), len(MOTH.bonds), len(MOTH.rings())) == (10, 11, 2)


def walk(g, k=1, seen=None):
    """The bonds of a walk that goes to the first neighbour without a mark, as numbers from 0."""
    seen = {k} if seen is None else seen
    used = []
    for j in sorted(g.near(k)):
        if j not in seen:
            seen.add(j)
            used.append(next(i for i, (a, b, _) in enumerate(g.bonds) if {a, b} == {k, j}))
            used += walk(g, j, seen)
    return used


@figure("f5-11-walk-over-all-atoms", size=(FULL, 2.3), kind="drawing",
        alt="Naphthalene as ten numbered carbon discs with eleven bonds. Nine bonds are thick and blue and have small arrows in the direction of the walk. Two bonds are orange and broken. The key says: nine led to a new atom, two "
            "lead to an atom that has a mark.")
def over_all(c):
    page(c, FULL, 2.3)
    at = put(FLAT, (4.4, 2.92), 1.33)
    used = walk(MOTH)
    left = [k for k in range(11) if k not in used]
    assert len(used) == 9 and len(left) == 2
    net(c, MOTH, at, r=0.29, colours={k: CHOSEN if k in used else LOST for k in range(11)}, widths={k: 3.0 if k in used else 2.4 for k in range(11)}, dashes={k: "dashed" for k in left},
        numbers=tags(MOTH, at, color="ink"), inks={1: CHOSEN}, fills={1: tint(CHOSEN, 0.75)})
    c.text((at[0][0], at[0][1] + (0.72 if at[0][1] > 2.9 else -0.72)), "")
    x = 8.5
    c.circle((x + 0.45, 4.6), 0.27, fill=tint(CHOSEN, 0.75), color=CHOSEN, width=1.6)
    c.text((x + 1.2, 4.6), STRUT + "the start: atom 1", pos="right", gap=0)
    c.segment((x, 3.55), (x + 0.9, 3.55), color=CHOSEN, width=3.0)
    c.text((x + 1.2, 3.55), STRUT + "9 bonds to a new atom", pos="right", gap=0)
    c.segment((x, 2.5), (x + 0.9, 2.5), color=LOST, width=2.4, dash="dashed")
    c.text((x + 1.2, 2.72), STRUT + "2 bonds to an atom", pos="right", gap=0)
    c.text((x + 1.2, 2.24), STRUT + "that has a mark", pos="right", gap=0)
    c.label((x, 1.2), r"9 = 10 - 1 \qquad 11 - 9 = 2", pos="right", gap=0)


GONE = ((1, 10), (4, 9))


@figure("f5-11-take-bonds-away", size=(FULL, 2.35), kind="drawing",
        alt="Left, naphthalene with ten atoms and eleven bonds. Right, the same atoms, and two bonds are taken away: the bond from 1 to 10 and the common side from 4 to 9. Broken orange lines with crosses stand at their places. "
            "The ten atoms still hang together on nine bonds.")
def away(c):
    page(c, FULL, 2.35)
    pairs = [tuple(sorted(b[:2])) for b in MOTH.bonds]
    gone = [pairs.index(p) for p in GONE]
    for x in (3.3, 10.16):
        at = put(FLAT, (x, 3.3), 1.12)
        cut = gone if x > 5 else []
        net(c, MOTH, at, r=0.26, colours={k: LOST for k in cut}, dashes={k: "dotted" for k in cut}, numbers=tags(MOTH, at, color="ink"))
        for k in cut:
            a, b = pairs[k]
            q = (at[a - 1] + at[b - 1]) / 2
            cross(c, *q, r=0.15, color=LOST)
        c.text((x, 0.95), STRUT + f"10 atoms, {11 - len(cut)} bonds, one piece")
        c.text((x, 0.42), STRUT + ("two bonds are gone; now each bond is needed" if cut else "two bonds more than a chain needs"), color=RAW, size=FINE)
    g = Graph(NAPHTHALENE)
    g.bonds = [b for k, b in enumerate(g.bonds) if k not in gone]
    assert g.pieces() == 1 and not g.rings() and all(g.pieces(k) == 2 for k in range(9))
    c.arrow((6.35, 3.3), (7.1, 3.3), color="muted", width=2.0)


@figure("f5-11-one-subtraction", size=(0.95 * FULL, 3.0), kind="drawing",
        alt="A table of nine molecules with their atoms, bonds and rings. Ethanol 3, 2, 0. Cyclohexane 6, 6, 1. Benzene 6, 6, 1. Menthol 11, 11, 1. Naphthalene 10, 11, 2. Caffeine 14, 15, 2. Sucrose 23, 24, 2. Adamantane 10, "
            "12, 3. Cholesterol 28, 31, 4.")
def subtraction(c):
    w = 0.95 * FULL
    page(c, w, 3.0)
    rows, want = [], (0, 1, 1, 1, 2, 2, 2, 3, 4)
    for name, line in (("ethanol", "CCO"), ("cyclohexane", "C1CCCCC1"), ("benzene", "c1ccccc1"), ("menthol", MENTHOL), ("naphthalene", NAPHTHALENE), ("caffeine", CAFFEINE), ("sucrose", SUCROSE),
                       ("adamantane", "C1C2CC3CC1CC(C2)C3"), ("cholesterol", CHOLESTEROL)):
        g = Graph(line)
        v, e = len(g.atoms), len(g.bonds)
        assert len(g.rings()) == e - v + 1 == want[len(rows)], name
        rows.append([name, str(v), str(e), rf"${e} - {v} + 1$", str(e - v + 1)])
    t = table.Table(c, rows, head=["molecule", "atoms", "bonds", "bonds minus atoms plus 1", "rings"], widths=[2.9, 1.7, 1.7, 4.4, 1.6], height=0.7, at=(0.25, 7.3), align=["left"] + ["center"] * 4)
    t.tint(col=4)


@figure("f5-11-two-pieces", size=(0.85 * FULL, 1.8), kind="drawing",
        alt="Sodium benzoate as a graph. Left alone a disc for the sodium ion with a plus. Right a ring of six carbons with one carbon and two oxygens beside it, one with a double bond and one with a minus. Two frames mark the two pieces.")
def two(c):
    w = 0.85 * FULL
    page(c, w, 1.8)
    card(c, 0.3, 0.95, 2.9, 4.4, color=CHOSEN, width=1.3, fill="#FBFCFD")
    card(c, 3.3, 0.95, 2.54 * w - 0.25, 4.4, color=CHOSEN, width=1.3, fill="#FBFCFD")
    c.circle((1.6, 2.7), 0.36, fill="white", color="ink", width=1.0)
    c.label((1.6, 2.7), r"\mathrm{Na}", pos="center", size=FINE)
    c.label((2.12, 3.12), "+", pos="center")
    g = Graph("[O]C(=O)c1ccccc1".replace("[O]", "O"))
    hexa = ring(6, (8.75, 2.7), 1.12, start=180)
    c3 = beside(hexa[0], 180, 1.12)
    at = [beside(c3, 240, 1.12), c3, beside(c3, 120, 1.12), *hexa]
    net(c, g, at, r=0.25)
    c.circle((8.75, 2.7), 0.6, color=RAW, width=1.4)
    c.label(beside(at[0], 180, 0.5), "-", pos="center")
    c.text((1.6, 0.45), STRUT + "piece 1")
    c.text((7.2, 0.45), STRUT + "piece 2")
    assert len(g.atoms) + 1 == 10 and len(g.bonds) == 9 and 9 - 10 + 2 == 1 == len(g.rings())


@figure("f5-11-ring-or-chain-bond", size=(FULL, 2.6), kind="drawing",
        alt="Menthol twice, each time with one bond taken away. Left, the bond from 4 to 5 in the ring: all eleven atoms still hang together, one piece. Right, the bond from 2 to 4 in the chain: three carbon atoms with a shaded ground have "
            "come off, two pieces.")
def ring_or_chain(c):
    page(c, FULL, 2.6)
    pairs = [tuple(sorted(b[:2])) for b in COOL.bonds]
    for x, cut, words, colour in ((3.3, (4, 5), "one piece: the bond was in a ring", GOOD), (10.16, (2, 4), "two pieces: the bond was in a chain", BAD)):
        k = pairs.index(cut)
        assert (k in COOL.in_ring()) == (colour == GOOD) and COOL.pieces(k) == (1 if colour == GOOD else 2)
        at = put(LEAVES, (x, 3.6), 1.1)
        fills = {j: tint(BAD, 0.75) for j in (1, 2, 3)} if colour == BAD else {}
        net(c, COOL, at, r=0.25, colours={k: LOST}, dashes={k: "dotted"}, fills=fills, numbers=tags(COOL, at, color="ink"))
        q = (at[cut[0] - 1] + at[cut[1] - 1]) / 2
        cross(c, *q, r=0.16, color=LOST)
        c.text((x, 0.45), STRUT + words, color=colour)
    c.segment((6.73, 0.3), (6.73, 6.3), color="light", width=1.0)


@figure("f5-11-three-rings-in-the-eye", size=(FULL, 1.85), kind="drawing",
        alt="Naphthalene three times with a coloured way along its bonds. First the left ring, six bonds. Then the right ring, six bonds. Then the outer edge, ten bonds, without the common side. Between the pictures stand a plus and an equals sign.")
def three(c):
    page(c, FULL, 1.85)
    pairs = [frozenset(b[:2]) for b in MOTH.bonds]
    ways = []
    for start in ({1, 2, 3, 4, 9, 10}, {4, 5, 6, 7, 8, 9}):
        ways.append({k for k, p in enumerate(pairs) if p <= start})
    ways.append(ways[0] ^ ways[1])
    assert [len(w) for w in ways] == [6, 6, 10]
    for x, way, colour, words in ((2.2, ways[0], CHOSEN, "6 bonds"), (6.73, ways[1], LOST, "6 bonds"), (11.26, ways[2], GOOD, "10 bonds")):
        at = put(FLAT, (x, 2.55), 0.84)
        net(c, MOTH, at, r=0.12, letters=False, colours={k: colour if k in way else "light" for k in range(11)}, widths={k: 3.6 if k in way else 1.4 for k in range(11)})
        c.text((x, 0.5), STRUT + words, color=colour)
    c.label((4.46, 2.55), "+", pos="center", size="Large")
    c.label((9.0, 2.55), "=", pos="center", size="Large")

"""F5, Chapter 11, Section 2: a line of SMILES is read with a finger, a pile and a waiting place for the digits."""

from _f5_11 import (BAD, CHOSEN, FINE, GOOD, LOST, MENTHOL, RAW, STRUT, Graph, bare, beside, card, layout, lines, net, page, put, ring, row, strip, tags,
                    tint, tt)

from chb.figlib import FULL, figure, molecules, table

ACETONE = Graph("CC(C)=O")
PEPPERMINT = Graph(MENTHOL)
PLACES = layout(PEPPERMINT, molecules.structure("structures/menthol.yaml"))
assert (PEPPERMINT.formula(), len(PEPPERMINT.atoms), len(PEPPERMINT.bonds)) == ("C10H20O", 11, 11)


def after(g, n):
    """The state after n signs."""
    return g.steps[n - 1]


def heap(c, x, y, atoms, width=1.1, size=""):
    """The pile: one card for each atom that waits, the last one on top."""
    c.segment((x - width / 2 - 0.1, y), (x + width / 2 + 0.1, y), color="ink", width=1.4)
    for k, n in enumerate(atoms):
        a = y + 0.06 + 0.52 * k
        c.rounded_rect(x - width / 2, a, x + width / 2, a + 0.46, 0.08, color=LOST, width=1.3, fill=tint(LOST, 0.85))
        c.text((x, a + 0.23), STRUT + f"atom {n}", size=size)


def cloak(c, x, y, waits, digits="1", w=1.55, size=""):
    """The places of the digits: a hook with its number, and the atom that waits there."""
    for k, d in enumerate(digits):
        a = y - 0.62 * k
        c.polygon([(x, a), (x + 0.5, a), (x + 0.5, a + 0.52), (x, a + 0.52)], fill=tint(GOOD, 0.8), color=GOOD, width=1.2)
        c.text((x + 0.25, a + 0.26), tt(d))
        c.polygon([(x + 0.5, a), (x + 0.5 + w, a), (x + 0.5 + w, a + 0.52), (x + 0.5, a + 0.52)], fill="white", color=GOOD, width=1.2)
        c.text((x + 0.5 + w / 2, a + 0.26), STRUT + (f"atom {waits[d]}" if d in waits else "empty"), color="ink" if d in waits else RAW, size=size)


@figure("f5-11-branch-on-the-pile", size=(FULL, 2.75), kind="drawing",
        alt="The line CC(C)=O in five pictures. One: two atoms, the finger on atom 2, an empty pile. Two: after the opening bracket the number of atom 2 lies on the pile. Three: atom 3 hangs on atom 2 and "
            "has the finger. Four: after the closing bracket the pile is empty and the finger is back on atom 2. Five: the oxygen, atom 4, is joined to atom 2 by a double bond.")
def branch(c):
    page(c, FULL, 2.75)
    g, at0 = ACETONE, [(0, 0), (0.87, 0.5), (1.73, 0), (0.87, 1.5)]
    starts = [s[1] for s in g.steps] + [len(g.line)]
    for k, n in enumerate((2, 3, 4, 5, 7)):
        x, y = 4.5 * (k % 3), 3.6 - 3.5 * (k // 3)
        card(c, x + 0.05, y + 0.05, x + 4.4, y + 3.3, fill="#FBFCFD")
        c.text((x + 0.35, y + 2.98), STRUT + f"{k + 1}.", color=RAW)
        strip(c, x + 0.72, y + 2.72, g.line, w=0.48, h=0.5, fills={i: tint(CHOSEN, 0.8) for i in range(starts[n])})
        _, _, atoms, bonds, last, pile, _ = after(g, n)
        at = [(x + 0.45 + 1.02 * p, y + 0.45 + 1.02 * q) for p, q in at0]
        net(c, g, at, r=0.25, atoms=atoms, bonds=bonds, inks={last: CHOSEN}, fills={last: tint(CHOSEN, 0.8)}, numbers={j: (str(j), a) for j, a in ((1, 90), (2, 270), (3, 90), (4, 0))})
        heap(c, x + 3.5, y + 0.5, pile, size=FINE)
        c.text((x + 3.5, y + 0.25), STRUT + ("the pile" if pile else "empty pile"), size=FINE, color=RAW)
    c.circle((9.6, 2.5), 0.25, fill=tint(CHOSEN, 0.8), color=CHOSEN, width=1.6)
    c.text((10.05, 2.5), STRUT + "the finger", pos="right", gap=0)
    heap(c, 9.95, 1.35, [2], size=FINE)
    c.text((10.75, 1.62), STRUT + "an atom that waits", pos="right", gap=0)
    lines(c, 9.3, 0.8, ["A bracket opens: put one on.", "It closes: take it off."], size=FINE, step=0.4)


@figure("f5-11-digit-waits", size=(FULL, 2.5), kind="drawing",
        alt="Two states of menthol. Left, after eight signs: four atoms, and in the place for the digit 1 stands atom 4. Right, after the second 1: ten atoms, the place is empty again, and a green bond from "
            "atom 10 to atom 4 closes a ring with six corners.")
def waits(c):
    page(c, FULL, 2.5)
    g = PEPPERMINT
    for x, n, atoms, words in ((3.2, 7, 4, "the first 1: atom 4 waits"), (10.1, 15, 10, "the second 1: a bond from 10 to 4")):
        step = after(g, n)
        assert step[0] == "1" and step[2] == atoms
        at = put(PLACES, (x - 0.3, 2.95), 0.92)
        end = g.steps[n][1]
        marks = {i: tint(CHOSEN, 0.8) for i in range(end)} | {i: tint(GOOD, 0.55) for i in range(end) if g.line[i] == "1"}
        strip(c, x - 3.0, 5.7, g.line, w=0.36, h=0.5, fills=marks)
        closed = {step[3] - 1: GOOD} if n == 15 else {}
        net(c, g, at, r=0.23, atoms=atoms, bonds=step[3], colours=closed, widths={k: 3.4 for k in closed}, inks={step[4]: CHOSEN} | ({4: GOOD} if n == 15 else {}),
            fills={step[4]: tint(CHOSEN, 0.8)}, numbers=tags(g, at))
        cloak(c, x + 0.65, 4.75, step[6])
        c.text((x, 0.35), STRUT + words, color=GOOD)
    assert g.bonds[after(g, 15)[3] - 1][:2] == (4, 10)
    c.segment((6.73, 0.3), (6.73, 6.1), color="light", width=1.0)


@figure("f5-11-six-signs", size=(FULL, 2.35), kind="drawing",
        alt="A table with six rows. Bracket open: the atom goes on the pile. Bracket close: back to the atom on top of the pile. The sign = : the next bond is double. The sign # : the next bond is triple. A digit "
            "from 1 to 9: one end of a ring waits, or is joined. A dot: a new piece begins, without a bond. Each row has an example.")
def six(c):
    page(c, FULL, 2.35)
    signs = (("(", "the atom goes on the pile", "CC(C)O"), (")", "back to the atom on top of the pile", "CC(C)O"), ("=", "the next bond is double", "CC=O"),
             (tt("#"), "the next bond is triple", "CC#N"), ("1", "one end of a ring waits here, or is joined", "C1CCCC1"), (".", "a new piece begins, without a bond", "CCO.O"))
    for _, _, line in signs:
        assert Graph(line).atoms
    t = table.Table(c, [[tt("1") + " to " + tt("9") if s == "1" else s if len(s) > 1 else tt(s), words, tt(line)] for s, words, line in signs],
                    head=["sign", "what it says", "example"], widths=[1.9, 7.6, 3.0], height=0.76, at=(0.48, 5.6), align=["center", "left", "center"])
    t.tint(col=0)


@figure("f5-11-read-the-line", size=(FULL, 2.75), kind="drawing",
        alt="Menthol after ten signs of 17. The line stands in 17 boxes, and the first ten have a blue ground. Below are seven atoms and six bonds, with the finger on atom 7. On the right the pile is empty, and atom 4 waits "
            "in the place for the digit 1.")
def read(c):
    page(c, FULL, 2.75)
    g, n = PEPPERMINT, 10
    _, start, atoms, bonds, last, pile, held = after(g, n)
    assert (atoms, bonds, last, pile, held) == (7, 6, 7, [], {"1": 4}) and start == 9
    mids = strip(c, 0.65, 5.75, g.line, w=0.715, h=0.75, fills={i: tint(CHOSEN, 0.8) for i in range(10)}, places=True)
    a = mids[9][0] + 0.3575
    c.segment((a, 5.6), (a, 6.7), color=CHOSEN, width=2.6)
    at = put(PLACES, (4.3, 2.7), 1.12)
    net(c, g, at, r=0.27, atoms=atoms, bonds=bonds, inks={last: CHOSEN}, fills={last: tint(CHOSEN, 0.8)}, numbers=tags(g, at))
    c.text((9.0, 4.55), STRUT + "7 atoms, 6 bonds", pos="right", gap=0)
    c.circle((9.27, 3.75), 0.25, fill=tint(CHOSEN, 0.8), color=CHOSEN, width=1.6)
    c.text((9.75, 3.75), STRUT + "the finger: atom 7", pos="right", gap=0)
    cloak(c, 9.0, 2.6, held)
    c.text((11.25, 2.86), STRUT + "waits", pos="right", gap=0)
    heap(c, 9.65, 1.6, pile)
    c.text((10.5, 1.62), STRUT + "the pile is empty", pos="right", gap=0)
    c.text((9.0, 0.7), STRUT + rf"The next sign is \texttt{{{g.line[10]}}}.", pos="right", gap=0, color=RAW)


@figure("f5-11-signs-it-refuses", size=(FULL, 1.75), kind="drawing",
        alt="The line CC[OH2+] in eight boxes. The first two have a blue ground, and the finger stands under the square bracket at place 3. Below is the answer of the program: position 3, found a square bracket; this reader has no "
            "square brackets, so it reads no charges and no hands.")
def refuses(c):
    page(c, FULL, 1.75)
    line = "CC[OH2+]"
    mids = strip(c, 2.9, 3.0, line, w=0.95, h=0.9, fills={0: tint(CHOSEN, 0.8), 1: tint(CHOSEN, 0.8), 2: tint(BAD, 0.75)}, places=True)
    c.arrow((mids[2][0], 1.95), (mids[2][0], 2.5), color=BAD, width=2.2)
    card(c, 0.4, 0.2, 13.06, 1.85, color=BAD, width=1.2)
    row(c, 0.65, 1.42, 'position 3: found "[";', pitch=0.19)
    row(c, 0.65, 0.98, "this reader has no square brackets,", pitch=0.19)
    row(c, 0.65, 0.54, "so it reads no charges and no hands", pitch=0.19)


def alcohol(line, corners, methyl, oxygen, at, r=0.92, start=90.0):
    """A ring with a methyl group and an OH group, for lines that begin with the methyl group."""
    g = Graph(line)
    p = ring(corners, at, r, start)
    places = []
    k = 0
    for j, s in enumerate(g.atoms, 1):
        if j == 1:
            places.append(None)
        elif s == "O":
            places.append(None)
        else:
            places.append(p[k])
            k += 1
    assert k == corners
    for j, angle in ((1, methyl), (g.atoms.index("O") + 1, oxygen)):
        places[j - 1] = beside(places[g.near(j)[0] - 1], angle, 0.95)
    return g, places


@figure("f5-11-check-line", size=(FULL, 1.75), kind="drawing",
        alt="Four line drawings, each a ring with one methyl group and one OH group. A: five corners, the two groups at corners side by side. B: six corners, one corner between the groups. C: five corners, one corner between "
            "the groups. D: four corners, the groups at corners across from each other.")
def check(c):
    page(c, FULL, 1.75)
    kinds = (("A", "CC1CCCC1O", 5, 162, 54, 162), ("B", "CC1CCCC(O)C1", 6, 150, 30, 150), ("C", "CC1CCC(O)C1", 5, 198, -18, 198), ("D", "CC1CC(O)C1", 4, 180, 0, 180))
    for k, (name, line, corners, methyl, oxygen, start) in enumerate(kinds):
        x = 1.75 + 3.35 * k
        g, at = alcohol(line, corners, methyl, oxygen, (x - 0.1, 2.35), start=start)
        bare(c, g, at)
        c.text((x - 0.1, 0.4), STRUT + name)
        assert len(g.rings()) == 1

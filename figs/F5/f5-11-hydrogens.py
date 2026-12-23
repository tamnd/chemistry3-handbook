"""F5, Chapter 11, Section 3: the hydrogens that nobody wrote."""

from _f5_11 import CHOSEN, FINE, GOOD, HANDS, LOST, RAW, STRUT, Graph, beside, card, layout, net, page, put, ring, tags, tint, tt

from chb.figlib import FULL, figure, molecules
from chb.figlib import elements as el

ACETONE = Graph("CC(C)=O")
PAIN = Graph("CC(=O)Nc1ccc(O)cc1")
assert PAIN.formula() == "C8H9NO2"


@figure("f5-11-usual-bonds", size=(0.95 * FULL, 1.9), kind="drawing",
        alt="Five cards. Carbon has a disc with four short lines, nitrogen three, and oxygen two. Sulfur has the numbers 2, 4 and 6, and phosphorus 3 and 5. A sixth card has fluorine, chlorine, bromine and iodine with one line each.")
def usual(c):
    w = 0.95 * FULL
    page(c, w, 1.9)
    step = (2.54 * w - 0.2) / 6
    angles = {4: (45, 135, 225, 315), 3: (90, 210, 330), 2: (30, 150), 1: (90,)}
    for k, s in enumerate(("C", "N", "O", "S", "P", "F")):
        x0, x = 0.1 + step * k, 0.1 + step * (k + 0.5)
        card(c, x0 + 0.06, 0.12, x0 + step - 0.06, 4.7, fill="#FBFCFD")
        numbers = HANDS[s]
        if s == "F":
            for j, t in enumerate(("F", "Cl", "Br", "I")):
                y = 3.85 - 0.65 * j
                assert HANDS[t] == (1,)
                c.segment((x, y), (x + 0.65, y), color=CHOSEN, width=2.0)
                c.circle((x - 0.2, y), 0.27, fill="white", color="ink", width=1.0)
                c.label((x - 0.2, y), rf"\mathrm{{{t}}}", pos="center", size=FINE, color=el.word_colour(t))
        else:
            for a in angles[numbers[0]]:
                c.segment((x, 2.95), beside((x, 2.95), a, 0.85), color=CHOSEN, width=2.0)
            c.circle((x, 2.95), 0.36, fill="white", color="ink", width=1.1)
            c.label((x, 2.95), rf"\mathrm{{{s}}}", pos="center", color=el.word_colour(s))
        c.text((x, 0.95), STRUT + (" or ".join(str(n) for n in numbers) if len(numbers) < 3 else "2, 4 or 6"), size="large")
        c.text((x, 0.45), STRUT + ("bond" if numbers == (1,) else "bonds"), size=FINE, color=RAW)


@figure("f5-11-add-the-hydrogens", size=(FULL, 2.4), kind="drawing",
        alt="Acetone in three pictures. One: at each atom stands the number of its bonds, 1 at the outer carbons, 4 at the middle carbon, 2 at the oxygen. Two: the outer carbons get 3 hydrogens each, the others none. Three: the "
            "sum, three carbons, six hydrogens and one oxygen, gives the formula.")
def add(c):
    page(c, FULL, 2.4)
    g = ACETONE
    used = [sum(o for a, b, o in g.bonds if k in (a, b)) for k in range(1, 5)]
    assert used == [1, 4, 1, 2] and g.h == [3, 0, 3, 0]
    base = layout(g, molecules.structure("structures/acetone.yaml"))
    for k, words in enumerate(("1. bonds so far", "2. hydrogens to fill up", "3. the sum")):
        x0 = 4.49 * k
        card(c, x0 + 0.05, 0.1, x0 + 4.42, 5.95, fill="#FBFCFD")
        c.text((x0 + 2.23, 5.5), STRUT + words)
        if k == 2:
            break
        at = put(base, (x0 + 2.23, 3.05), 1.15)
        words = [str(n) for n in used] if k == 0 else [str(HANDS[s][0]) + "-" + str(n) for s, n in zip(g.atoms, used, strict=True)]
        where = {1: 90 if k == 0 else 270, 2: 270, 3: 90 if k == 0 else 270, 4: 180}
        net(c, g, at, r=0.3)
        for j in range(1, 5):
            if k == 0:
                c.text(beside(at[j - 1], where[j], 0.6), STRUT + words[j - 1], color=CHOSEN)
            else:
                h = g.h[j - 1]
                c.label(beside(at[j - 1], where[j], 0.62 if where[j] != 180 else 1.0), rf"{HANDS[g.atoms[j - 1]][0]}-{used[j - 1]}={h}", pos="center", size=FINE, color=GOOD if h else RAW)
        c.text((x0 + 2.23, 0.6), STRUT + ("the double bond counts 2" if k == 0 else "usual number minus bonds"), size=FINE, color=RAW)
    x = 2 * 4.49 + 2.23
    for j, (n, s) in enumerate(((3, "C"), (6, "H"), (1, "O"))):
        y = 4.55 - 0.72 * j
        c.label((x - 0.35, y), rf"{n}", pos="center")
        c.circle((x + 0.3, y), 0.28, fill="white", color="ink", width=1.0)
        c.label((x + 0.3, y), rf"\mathrm{{{s}}}", pos="center", color=el.word_colour(s))
    c.segment((x - 1.1, 2.55), (x + 1.1, 2.55), color="ink", width=1.0)
    c.label((x, 1.85), r"\mathrm{C_3H_6O}", pos="center", size="large")
    c.label((x, 0.6), r"6 = 3 + 0 + 3 + 0", pos="center", size=FINE, color=RAW)
    assert g.formula() == "C3H6O"


@figure("f5-11-flat-lines-small-letters", size=(FULL, 2.7), kind="drawing",
        alt="Two rings with six carbons. Left, the line C1CCCCC1 with large letters: each carbon has two bonds in the ring and gets two hydrogens, C6H12. Right, the line c1ccccc1 with small letters: a circle in the ring stands "
            "for the third bond of each carbon, and each gets one hydrogen, C6H6.")
def small(c):
    page(c, FULL, 2.7)
    for x, line, formula, sums, colour in ((3.4, "C1CCCCC1", r"\mathrm{C_6H_{12}}", "4 - 2 = 2", CHOSEN), (10.06, "c1ccccc1", r"\mathrm{C_6H_6}", "4 - 2 - 1 = 1", LOST)):
        g = Graph(line)
        at = ring(6, (x, 3.35), 1.12)
        strip(c, x - 1.6, line, colour)
        if g.small[0]:
            c.circle((x, 3.35), 0.68, color=LOST, width=2.0)
        net(c, g, at, r=0.24)
        for k in range(1, 7):
            h = g.h[k - 1]
            a = 90 - 60 * (k - 1)
            for d in ((0,) if h == 1 else (-17, 17)):
                q = beside(at[k - 1], a + d, 0.85)
                c.segment(beside(at[k - 1], a + d, 0.24), beside(at[k - 1], a + d, 0.67), color=RAW, width=1.1)
                c.label(q, r"\mathrm{H}", pos="center", size=FINE)
        c.label((x, 0.95), rf"{sums}\ \ \mathrm{{for\ each\ C}}", pos="center", color=colour)
        c.label((x, 0.38), formula, pos="center")
    assert Graph("C1CCCCC1").formula() == "C6H12" and Graph("c1ccccc1").formula() == "C6H6"
    c.segment((6.73, 0.3), (6.73, 6.6), color="light", width=1.0)


def strip(c, x, line, colour):
    for k, s in enumerate(line):
        a = x + 0.4 * k
        c.polygon([(a, 6.05), (a + 0.4, 6.05), (a + 0.4, 6.57), (a, 6.57)], fill=tint(colour, 0.85), color="ink", width=0.8)
        c.text((a + 0.2, 6.31), tt(s))


@figure("f5-11-check-hydrogens", size=(0.95 * FULL, 1.75), kind="drawing",
        alt="Paracetamol as discs and lines with numbers from 1 to 11 at its atoms, and a circle in the flat ring: the methyl end is 1, the carbon beside it 2, its double-bonded oxygen 3, the nitrogen 4, the ring carbons 5 to 8, 10 and 11, and the oxygen on the ring 9. The hydrogens are left out.")
def check(c):
    w = 0.95 * FULL
    page(c, w, 1.75)
    at = put(layout(PAIN, molecules.structure("structures/paracetamol.yaml")), (2.54 * w / 2, 2.2), 1.3)
    xs = [p[0] for p in at]
    ys = [p[1] for p in at]
    assert max(xs) - min(xs) < 12 and max(ys) - min(ys) < 3.6, (max(xs) - min(xs), max(ys) - min(ys))
    flat = [p for p, small in zip(at, PAIN.small, strict=True) if small]
    assert len(flat) == 6
    c.circle(sum(flat) / 6, 0.72, color=LOST, width=1.8)
    net(c, PAIN, at, r=0.24, numbers=tags(PAIN, at))



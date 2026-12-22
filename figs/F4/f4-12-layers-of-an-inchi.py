"""F4, Chapter 12, fig:smi-cake. The layers of the InChI of L-alanine, and how many drawings still fit after each one."""

from _f4_12 import COUNT, MARK, MINUS, PLUS, flat, graph, molecules, mono, numbered, page, parts, skeleton, tint

from chb import molecule as mole
from chb.figlib import FULL, figure

ALANINE = molecules.structure("structures/alanine-l.yaml")
INCHI = "InChI=1S/C3H7NO2/c1-2(4)3(5)6/h2H,4H2,1H3,(H,5,6)/t2-/m0/s1"
numbered(INCHI, ALANINE)
LAYER = parts(INCHI)
FORMULA = 391                                              # molecules with C3H7NO2 and usual numbers of bonds, counted by a program
SAME = ("CC(N)C(=O)O", "CC(=N)C(O)O", "CC(N)=C(O)O", "C=C(N)C(O)O")      # all with the same atoms joined
ROWS = ((LAYER["f"], "the formula", COUNT), ("c" + LAYER["c"], "the bonds", MARK), ("h" + LAYER["h"], "the hydrogens", PLUS),
        ("t" + LAYER["t"] + "/m" + LAYER["m"] + "/s" + LAYER["s"], "the hand", MINUS))


def four():
    out = [mole.read(s) for s in SAME]
    for m in out:
        assert m.formula == ALANINE.formula
        assert {frozenset((b.a, b.b)) for b in m.bonds} == {frozenset((b.a, b.b)) for b in ALANINE.bonds}
    return out


@figure("f4-12-layers-of-an-inchi", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="Four rows, one for each layer of the InChI of L-alanine. After the formula 391 drawings fit, shown as 391 small squares. After the bonds 4 fit, "
            "which differ in the place of the double bond. After the hydrogens one fits, alanine without a hand, and that is two substances. After the hand one is left, L-alanine.")
def layers(c):
    page(c, FULL, 3.6)
    ys = (8.2, 5.95, 3.65, 1.45)
    for k, ((words, note, colour), y) in enumerate(zip(ROWS, ys, strict=True)):
        c.rounded_rect(0.2, y - 0.1, 5.15, y + 0.5, 0.08, fill=tint(colour, 0.84), color=colour, width=0.9)
        c.text((2.675, y + 0.2), mono(words), size="small")
        c.text((2.675, y - 0.42), rf"\strut {note}", color=colour)
        c.arrow((5.3, y + 0.1), (6.0, y + 0.1), color="muted", width=1.0)
        c.text((6.55, y + 0.1), r"\strut " + ("391", "4", "1", "1")[k], color="ink", size="large")
        if k:
            c.segment((0.2, y + 1.18), (13.26, y + 1.18), color="light", width=0.8)
    d, wide = 0.105, 56
    for n in range(FORMULA):
        x, y = 7.25 + d * (n % wide), 8.3 - d * (n // wide)
        c.path([(x, y), (x + 0.8 * d, y), (x + 0.8 * d, y + 0.8 * d), (x, y + 0.8 * d)], closed=True, fill=COUNT, color=None)
    for i, m in enumerate(four()):
        graph(c, m, (7.78 + 1.6 * i, ys[1] + 0.05), bond=0.44, r=0.13, at=ALANINE.xy, letter="tiny")
    skeleton(c, flat(ALANINE), (8.15, ys[2] + 0.1), 0.62)
    c.label((9.7, ys[2] + 0.35), r"\strut one drawing,", pos="right", math=False, gap=0, color="mutedtext")
    c.label((9.7, ys[2] - 0.1), r"\strut two hands", pos="right", math=False, gap=0, color="mutedtext")
    skeleton(c, ALANINE, (8.15, ys[3] + 0.1), 0.62)
    c.label((9.7, ys[3] + 0.1), r"\strut L-alanine", pos="right", math=False, gap=0, color="mutedtext")

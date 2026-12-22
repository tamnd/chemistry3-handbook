"""F4, Chapter 12, fig:smi-four. Four walks through ethanol and the four lines that they write."""

from _f4_12 import graph, line, molecules, page, text, trail, write

from chb.figlib import FULL, figure

ETHANOL = molecules.structure("structures/ethanol.yaml")
WALKS = ([1, 2, 3], [3, 2, 1], [2, 3, 1], [2, 1, 3])
LINES = [write(ETHANOL, w) for w in WALKS]
assert [text(t) for t in LINES] == ["CCO", "OCC", "C(O)C", "C(C)O"]


@figure("f4-12-four-lines-one-molecule", size=(FULL, 1.6), aspect="auto", kind="drawing",
        alt="Four times the same three discs C, C and O, with arrows for four walks. From the end carbon to the oxygen: C C O. From the oxygen back: "
            "O C C. From the middle first to the oxygen, then to the other carbon: C, O in brackets, C. From the middle first to the carbon, then "
            "to the oxygen: C, C in brackets, O.")
def four_lines_one_molecule(c):
    page(c, FULL, 1.6)
    for k, toks in enumerate(LINES):
        x = 1.72 + 3.36 * k
        g = graph(c, ETHANOL, (x, 2.55), bond=1.2, r=0.25)
        trail(c, g, toks, mol=ETHANOL)
        line(c, x, 0.7, toks, pitch=0.34, size="large", centre=True)
        if k:
            c.segment((x - 1.68, 0.3), (x - 1.68, 3.7), color="light", width=0.8)

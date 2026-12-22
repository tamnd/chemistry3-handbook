"""F4, Chapter 12, fig:smi-key. The InChIKey of L-alanine in its parts, and the layers from which each part is made."""

from _f4_12 import COUNT, MARK, MINUS, PLUS, molecules, mono, numbered, page, tint

from chb.figlib import FULL, figure

INCHI = "InChI=1S/C3H7NO2/c1-2(4)3(5)6/h2H,4H2,1H3,(H,5,6)/t2-/m0/s1"
numbered(INCHI, molecules.structure("structures/alanine-l.yaml"))
KEY = "QNAYBMKLOCPYGJ-REOHCLBHSA-N"
FIRST, SECOND = "C3H7NO2/c1-2(4)3(5)6/h2H,4H2,1H3,(H,5,6)", "t2-/m0/s1"
assert INCHI == f"InChI=1S/{FIRST}/{SECOND}"


@figure("f4-12-key-anatomy", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="The key QNAYBMKLOCPYGJ-REOHCLBHSA-N in five boxes. The first 14 letters are made from the formula, the bonds and the hydrogens. The next eight are made from "
            "the layers of the hand. S means standard, A means version 1, and the last letter N means that no hydrogen ion was added or taken away.")
def anatomy(c):
    page(c, FULL, 2.3)
    p, y, x = 0.4, 4.3, 1.33
    boxes = ((0, 14, MARK), (15, 23, MINUS), (23, 24, COUNT), (24, 25, COUNT), (26, 27, PLUS))
    for a, b, col in boxes:
        c.rounded_rect(x + a * p + 0.02, y - 0.35, x + b * p - 0.02, y + 0.35, 0.07, fill=tint(col, 0.84), color=col, width=1.0)
    for i, ch in enumerate(KEY):
        c.text((x + (i + 0.5) * p, y), r"\smash{" + mono(ch) + r"}\vphantom{X}", size="large", box=(p, 0.5))
    mid = lambda a, b: x + p * (a + b) / 2  # noqa: E731
    c.text((mid(0, 14), y + 0.72), r"\strut 14 letters", color=MARK)
    c.text((mid(15, 23), y + 0.72), r"\strut 8 letters", color=MINUS)
    c.text((mid(23, 25), y + 0.72), r"\strut S, A", color=COUNT)
    c.text((mid(26, 27), y + 0.72), r"\strut 1", color=PLUS)
    c.rounded_rect(0.25, 1.35, 8.05, 2.0, 0.07, fill="white", color=MARK, width=1.0)
    c.text((4.15, 1.675), mono(FIRST), size="small")
    c.arrow((mid(0, 14), 2.08), (mid(0, 14), y - 0.45), color=MARK, width=1.3)
    c.text((4.15, 0.95), r"\strut formula, bonds, hydrogens", color=MARK)
    c.rounded_rect(8.25, 1.35, 10.35, 2.0, 0.07, fill="white", color=MINUS, width=1.0)
    c.text((9.3, 1.675), mono(SECOND), size="small")
    c.arrow((9.1, 2.08), (mid(15, 23), y - 0.45), color=MINUS, width=1.3)
    c.text((9.3, 0.95), r"\strut the hand", color=MINUS)
    c.label((10.55, 2.45), r"\strut standard,", pos="right", math=False, gap=0, color=COUNT)
    c.label((10.55, 2.02), r"\strut version 1", pos="right", math=False, gap=0, color=COUNT)
    c.arrow((mid(23, 25), 2.75), (mid(23, 25), y - 0.45), color=COUNT, width=1.1)
    c.label((10.7, 1.3), r"\strut no $\mathrm{H^+}$", pos="right", math=False, gap=0, color=PLUS)
    c.label((10.7, 0.87), r"\strut added or lost", pos="right", math=False, gap=0, color=PLUS)
    c.arrow((mid(26, 27) + 0.12, 1.62), (mid(26, 27), y - 0.45), color=PLUS, width=1.1)

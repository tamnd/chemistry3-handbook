"""F4, Chapter 12, fig:smi-one. The four lines of ethanol go into the program, and one InChI comes out."""

from _f4_12 import MARK, line, molecules, mono, numbered, page, text, tint, write

from chb.figlib import FULL, figure

ETHANOL = molecules.structure("structures/ethanol.yaml")
LINES = [write(ETHANOL, w) for w in ([1, 2, 3], [3, 2, 1], [2, 3, 1], [2, 1, 3])]
INCHI = "InChI=1S/C2H6O/c1-2-3/h3H,2H2,1H3"
numbered(INCHI, ETHANOL)


@figure("f4-12-one-structure-one-inchi", size=(FULL, 1.45), aspect="auto", kind="drawing",
        alt="On the left four lines for ethanol, C C O, O C C, C with O in brackets and C, and C with C in brackets and O. Four arrows lead into a box, "
            "the InChI program. One arrow leads out of it to one InChI.")
def one_structure(c):
    page(c, FULL, 1.45)
    c.rounded_rect(3.35, 0.45, 5.55, 3.25, 0.15, fill=tint(MARK, 0.86), color=MARK, width=1.1)
    c.text((4.45, 2.15), r"\strut InChI")
    c.text((4.45, 1.65), r"\strut program")
    for k, toks in enumerate(LINES):
        y = 3.05 - 0.8 * k
        line(c, 1.15, y, toks, centre=True, pitch=0.3)
        assert text(toks)
        c.arrow((2.0, y), (3.3, 2.5 - 0.43 * k), color="muted", width=1.1)
    c.arrow((5.6, 1.85), (6.45, 1.85), color=MARK, width=1.4)
    c.rounded_rect(6.55, 1.5, 13.3, 2.2, 0.08, fill="white", color=MARK, width=1.0)
    c.text((9.925, 1.85), mono(INCHI), size="small")

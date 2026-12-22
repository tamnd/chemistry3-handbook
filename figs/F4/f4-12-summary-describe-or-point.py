"""F4, Chapter 12, fig:smi-summary. The four codes of ethanol: two describe the molecule, two point to it."""

from _f4_12 import COUNT, MARK, code, molecules, numbered, page, skeleton, tint

from chb.figlib import FULL, figure

ETHANOL = molecules.structure("structures/ethanol.yaml")
INCHI, KEY, CAS = "InChI=1S/C2H6O/c1-2-3/h3H,2H2,1H3", "LFQSCWFLJHTTHZ-UHFFFAOYSA-N", "64-17-5"
numbered(INCHI, ETHANOL)
assert ETHANOL.smiles == "CCO"


@figure("f4-12-summary-describe-or-point", size=(FULL, 2.9), aspect="auto", kind="map",
        alt="Two fields. In the field of codes that describe: the drawing of ethanol, the SMILES C C O, with arrows both ways, made by you or a program, and the InChI, which a program makes from "
            "either and reads back. In the field of codes that point: the InChIKey, which a program makes from the InChI with no way back, and the CAS number 64-17-5, which a register gives.")
def summary(c):
    page(c, FULL, 2.9)
    for x0, x1, col, words in ((0.1, 8.15, MARK, "describe: you can draw from them"), (8.95, 13.36, COUNT, "point: you can search")):
        c.rounded_rect(x0, 0.15, x1, 7.2, 0.12, fill=tint(col, 0.93), color=None)
        c.text(((x0 + x1) / 2, 6.8), rf"\strut {words}", color=col)

    def box(x0, y0, x1, y1, name, col):
        c.rounded_rect(x0, y0, x1, y1, 0.08, fill="white", color=col, width=1.0)
        c.label((x0 + 0.15, y1 - 0.3), rf"\strut {name}", pos="right", math=False, gap=0, color=col)

    box(0.35, 4.3, 3.15, 6.3, "drawing", MARK)
    skeleton(c, ETHANOL, (1.75, 5.0), 0.8)
    box(5.35, 4.3, 7.9, 6.3, "SMILES", MARK)
    code(c, 6.15, 5.0, "CCO", size="large")
    c.arrow((3.3, 5.55), (5.2, 5.55), color=MARK, width=1.5)
    c.arrow((5.2, 4.9), (3.3, 4.9), color=MARK, width=1.5)
    c.text((4.25, 5.95), r"\strut you", color=MARK)
    box(0.35, 0.45, 7.9, 2.0, "InChI", MARK)
    code(c, 0.55, 0.95, INCHI, size="small")
    c.arrow((1.35, 4.2), (1.35, 2.1), color="muted", width=1.5)
    c.arrow((2.15, 2.1), (2.15, 4.2), color="muted", width=1.5)
    c.arrow((6.6, 4.2), (6.6, 2.1), color="muted", width=1.5)
    c.text((4.35, 3.15), r"\strut a program", color="mutedtext")
    box(9.15, 0.45, 13.16, 2.4, "InChIKey", COUNT)
    code(c, 9.35, 1.4, KEY[:15], size="small")
    code(c, 9.35, 0.9, KEY[15:], size="small")
    c.arrow((8.0, 1.2), (9.05, 1.2), color="muted", width=1.5)
    box(9.15, 4.75, 13.16, 6.3, "CAS number", COUNT)
    code(c, 9.35, 5.3, CAS)
    c.text((11.15, 3.85), r"\strut a register gives it", color="mutedtext")
    c.arrow((11.15, 4.15), (11.15, 4.65), color="muted", width=1.5)
    c.text((11.15, 2.85), r"\strut no way back", color="mutedtext")

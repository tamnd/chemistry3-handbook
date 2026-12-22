"""F4, Chapter 12, fig:smi-codes. The four codes of caffeine side by side, and what each can do."""

from _f4_12 import COUNT, MARK, MINUS, PLUS, cross, hook, molecules, mono, numbered, page, tint

from chb.figlib import FULL, figure

CAFFEINE = molecules.structure("structures/caffeine.yaml")
SMILES = "Cn1cnc2c1c(=O)n(C)c(=O)n2C"
INCHI = "InChI=1S/C8H10N4O2/c1-10-4-9-6-5(10)7(13)12(3)8(14)11(6)2/h4H,1-3H3"
numbered(INCHI, CAFFEINE)
assert CAFFEINE.smiles == SMILES
KEY, CAS = "RYYVLZVUVIJVGH-UHFFFAOYSA-N", "58-08-2"
ROWS = (("SMILES", (SMILES,), MARK, (1, 0, 1)), ("InChI", (INCHI[:27], INCHI[27:47], INCHI[47:]), PLUS, (1, 1, 1)),
        ("InChIKey", (KEY,), MINUS, (0, 1, 1)), ("CAS number", (CAS,), COUNT, (0, 1, 0)))


@figure("f4-12-four-codes", size=(FULL, 3.2), aspect="auto", kind="drawing",
        alt="A table with four rows. From a SMILES you can draw the molecule, and you can make it yourself, but it is not the same for everybody. An InChI does all three. An InChIKey is the "
            "same for everybody and a program makes it, but you cannot draw from it. A CAS number is the same for everybody, but you can neither draw from it nor make it.")
def four(c):
    page(c, FULL, 3.2)
    cols = (8.35, 10.25, 12.2)
    for x, a, b in zip(cols, ("you can", "the same", "you can"), ("draw from it", "for everybody", "make it"), strict=True):
        c.text((x, 7.75), rf"\strut {a}", color="mutedtext")
        c.text((x, 7.35), rf"\strut {b}", color="mutedtext")
    y = 6.95
    for (name, words, col, can), h in zip(ROWS, (1.45, 2.05, 1.45, 1.45), strict=True):
        c.segment((0.2, y), (13.26, y), color="light", width=0.8)
        m = y - h / 2
        c.rounded_rect(0.2, y - h + 0.1, 7.15, y - 0.1, 0.08, fill=tint(col, 0.9), color=None)
        c.label((0.4, y - 0.42), rf"\strut {name}", pos="right", math=False, gap=0, color=col)
        for i, w in enumerate(words):
            c.label((0.4, y - 0.95 - 0.38 * i), r"\strut " + mono(w), pos="right", math=False, gap=0, size="small")
        for x, ok in zip(cols, can, strict=True):
            (hook if ok else cross)(c, x, m, 0.2)
        y -= h

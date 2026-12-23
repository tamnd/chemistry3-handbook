"""O1, Chapter 14, fig:map-check-five. A case with five empty lines."""

from _o1_14 import GATES, INKS, mol, page, plus, words

from chb.figlib import FULL, figure

H = 2.35


@figure("o1-14-check-five-lines", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Above, a chain with a branch: a carbon atom with bromine, then a CH2, then a carbon atom with two methyl groups. "
            "Its partner is an ion of two carbon atoms and a sulfur atom with a minus sign. Below stand five empty lines with "
            "the words electrons, places, charges, shape and hill.")
def check_five(c):
    page(c, FULL, H)
    d = mol(c, "1-bromo-3-methylbutane", 2.6, 4.9, 0.9)
    plus(c, d.box[2] + 0.6, 4.9)
    mol(c, "ethanethiolate", d.box[2] + 1.2, 4.9, 0.9)
    for k, t in enumerate(GATES):
        y = 3.55 - 0.72 * k
        words(c, 0.5, y, str(k + 1), INKS[k])
        words(c, 0.9, y, t, INKS[k], "right")
        c.segment((3.1, y - 0.22), (12.9, y - 0.22), color="muted", width=0.6)

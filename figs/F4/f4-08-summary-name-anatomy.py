"""F4, Chapter 8, fig:chn-summary. The name 5-methylhex-2-ene with each part and the question that it answers."""

from _f4_chain import CHAIN, COUNT, SIDE, WHERE, bent, dots, numbers, page, skeleton
from _f4_tags import word

from chb.figlib import FULL, figure, molecules

MOL = molecules.structure("structures/2e-5-methylhex-2-ene.yaml")
WAY = [1, 2, 3, 4, 5, 6]
PARTS = (("5-", 0.8, WHERE, "place of the branch"), ("methyl", 1.5, SIDE, "the branch"), ("hex", 1.0, CHAIN, "six in the chain"),
         ("-2-", 0.85, WHERE, "place of the double bond"), ("ene", 1.0, COUNT, "one double bond"))
assert "".join(p[0] for p in PARTS) == "5-methylhex-2-ene" and MOL.formula == "C7H14"
assert [(b.a + 1, b.b + 1) for b in MOL.bonds if b.order == 2] == [(2, 3)]
assert sorted(MOL.neighbours(5)) == [4, 6, 7]


@figure("f4-08-summary-name-anatomy", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="The name 5-methylhex-2-ene in five tags. 5 is the place of the branch, methyl is the branch, hex says six carbons in the chain, 2 is the place of "
            "the double bond, and ene says one double bond. Beside it the skeleton with the numbers 1 to 6, the double bond between 2 and 3, and the "
            "branch at 5.")
def summary_name_anatomy(c):
    page(c, FULL, 2.3)
    x = 0.3
    for k, (words, w, colour, note) in enumerate(PARTS):
        x = word(c, x, 4.3, ((words, w, colour, ""),))
        mid, low = x - w / 2, 3.55 - 0.62 * k
        c.segment((mid, 4.25), (mid, low + 0.05), color=colour, width=0.8)
        c.segment((mid, low + 0.05), (6.1, low + 0.05), color=colour, width=0.8)
        c.text((6.2, low + 0.05), rf"\strut {note}", pos="right", gap=0, color=colour)
    d = skeleton(c, bent(MOL, 30, -30, 30, -30, 30, -90), (11.2, 4.2), bond=0.85)
    dots(c, d, WAY, CHAIN)
    dots(c, d, [7], SIDE, r=0.13)
    numbers(c, d, WAY, WHERE)

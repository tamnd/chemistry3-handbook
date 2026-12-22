"""F4, Chapter 2, fig:sym-brackets. The formula Fe2(SO4)3 is opened in two steps, first the groups and then the atoms."""

from _f4_signs import COUNT, MARK, MINUS, PLUS, STRUT, mass, page, tag

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

GOT = ch.atoms_of("Fe2(SO4)3")
assert GOT == {"Fe": 2, "S": 3, "O": 12} and sum(GOT.values()) == 17 and f"{mass('Fe2(SO4)3'):.2f}" == "399.86"


@figure("f4-02-brackets-open-out", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Three rows. The formula Fe2(SO4)3. Its groups: two Fe and three SO4. Its atoms: 2 iron, 3 times 1 is 3 sulfur, 3 times 4 is "
            "12 oxygen, 17 in all.")
def brackets_open_out(c):
    page(c, FULL, 2.2)
    for y, words in ((4.75, "the formula"), (3.1, "its groups"), (1.2, "its atoms")):
        c.text((0.15, y), STRUT + words, pos="right", gap=0, color="mutedtext")
    x = tag(c, 4.1, 4.4, r"\mathrm{Fe_2}", 1.3, PLUS, math=True, h=0.72)
    tag(c, x, 4.4, r"\mathrm{(SO_4)_3}", 2.2, MINUS, math=True, h=0.72)
    c.arrow((4.75, 4.32), (3.95, 3.55), color=PLUS, width=1.4)
    c.arrow((6.5, 4.32), (8.2, 3.55), color=MINUS, width=1.4)
    for k in range(2):
        tag(c, 3.05 + 1.0 * k, 2.8, r"\mathrm{Fe}", 0.85, PLUS, math=True)
    for k in range(3):
        tag(c, 6.3 + 1.6 * k, 2.8, r"\mathrm{SO_4}", 1.35, MINUS, math=True)
    c.arrow((3.95, 2.72), (3.95, 2.05), color=PLUS, width=1.4)
    c.arrow((7.2, 2.72), (6.95, 2.05), color=MINUS, width=1.4)
    c.arrow((9.3, 2.72), (9.55, 2.05), color=MINUS, width=1.4)
    for x, tex, name, colour in ((3.95, "2", "iron", PLUS), (6.75, r"3\times 1 = 3", "sulfur", MINUS), (9.75, r"3\times 4 = 12", "oxygen", MINUS)):
        c.label((x, 1.6), tex, pos="center", color=colour)
        c.text((x, 1.05), STRUT + name)
    c.segment((3.05, 0.72), (12.9, 0.72), color="light", width=0.8)
    c.text((12.0, 1.6), STRUT + "17", color=MARK)
    c.text((12.0, 1.05), STRUT + "atoms", color=MARK)
    c.text((8.0, 0.35), STRUT + "the 3 behind the bracket reaches all that is in it", color=COUNT)

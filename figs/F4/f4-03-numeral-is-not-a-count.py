"""F4, Chapter 3, fig:sal-numeral. Iron(II) oxide and iron(III) oxide as boxes of ions."""

from _f4_tags import page

from chb.figlib import WIDE, figure
from chb.figlib import elements as el

BOX = ((0.3, 2, 4, "FeO", "iron(II) oxide"), (5.75, 3, 6, "Fe_2O_3", "iron(III) oxide"))


@figure("f4-03-numeral-is-not-a-count", size=(WIDE, 1.95), aspect="auto", kind="particles",
        alt="Two boxes of ions. The left box, iron(II) oxide, FeO, has four iron ions with two positive charges and four "
            "oxide ions. The right box, iron(III) oxide, Fe2O3, has four iron ions with three positive charges and six "
            "oxide ions. Under each box the charges add up to zero.")
def numeral_is_not_a_count(c):
    page(c, WIDE, 1.95)
    for x, q, oxides, tex, words in BOX:
        assert 4 * q == 2 * oxides
        c.rounded_rect(x, 1.0, x + 4.75, 4.0, 0.12, color="muted", width=0.8)
        step = 1.12
        for k in range(4):
            el.atom(c, (x + 0.7 + step * k, 3.45), "Fe", r=0.4, charge=q)
        for k in range(oxides):
            row, col = (0, k) if k < 4 else (1, k - 4)
            el.atom(c, (x + 0.7 + step * col + (0.56 if row else 0), 2.5 - 0.95 * row), "O", r=0.4, charge=-2)
        c.label((x + 0.1, 4.45), rf"\mathrm{{{tex}}}", pos="right", gap=0)
        c.text((x + 4.75, 4.45), r"\strut " + words, pos="left", gap=0)
        c.label((x + 2.375, 0.5), rf"4 \times {q} \;=\; {oxides} \times 2", pos="center")

"""F4, Chapter 3, fig:sal-plus-seven. The permanganate ion: a real charge of the whole and a number from an account."""

from _f4_oxo import brackets, oxo, page
from _f4_tags import COUNT, MARK

from chb.figlib import WIDE, figure

assert 7 + 4 * -2 == -1


@figure("f4-03-plus-seven-is-a-rule", size=(WIDE, 1.45), aspect="auto", kind="structure",
        alt="The permanganate ion in square brackets: manganese with four oxygens around it, three with double bonds "
            "and one with a single bond. A line from the one negative charge outside the bracket says: measured, it "
            "belongs to the whole ion. A line from manganese says: plus seven, from the account, and no charge.")
def plus_seven_is_a_rule(c):
    page(c, WIDE, 1.45)
    x, y = 5.4, 1.85
    oxo(c, x, y, "Mn", (2, 2, 2, 1), minus=(3,))
    brackets(c, x, y, "-")
    c.arrow((8.1, 3.12), (x + 1.8, 3.12), color=MARK, width=1.2)
    c.text((8.2, 3.12), "one charge,", pos="right", gap=0, color=MARK)
    c.text((8.2, 2.67), "for the whole ion", pos="right", gap=0, color=MARK)
    c.text((3.0, 1.28), "+7, from the account", pos="left", gap=0, color=COUNT)
    c.text((3.0, 0.83), "for manganese", pos="left", gap=0, color=COUNT)
    c.path([(3.1, 1.28), (x - 0.38, 1.7)], color=COUNT, width=1.2, arrow="->")

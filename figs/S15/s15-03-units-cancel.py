"""S15, Chapter 3, fig:tbl-units-cancel. The same two numbers, once divided and once multiplied, with their units."""

from _s15 import MARK, ONE, page

from chb.figlib import FULL, figure

assert f"{10 / 58.44:.2f}" == "0.17"
assert round(10 * 58.44) == 584


def strike(c, x, y):
    """A line through a unit at (x, y)."""
    c.segment((x - 0.16, y - 0.2), (x + 0.16, y + 0.24), color=MARK, width=1.6)


@figure("s15-03-units-cancel", size=(FULL, 2.0), kind="drawing",
        alt="Two sums. Upper one: 10 g divided by 58.4 g/mol. The sign g stands over and under the line and is crossed out, and 0.17 mol is left. Lower one: 10 g times 58.4 g/mol. Nothing can be crossed out, and the result 584 has the unit g times g for each mol, which is not mol.")
def f(c):
    page(c, FULL, 2.0)
    # divided
    c.label((3.3, 4.3), r"10\ \mathrm{g}", pos="center", size="large")
    c.segment((1.7, 3.85), (4.9, 3.85), width=1.0)
    c.label((3.3, 3.4), r"58.4\ \mathrm{g/mol}", pos="center", size="large")
    strike(c, 3.55, 4.26)
    strike(c, 3.24, 3.36)
    c.label((5.7, 3.85), "=", pos="center", size="large")
    c.label((7.3, 3.85), r"0.17\ \mathrm{mol}", pos="center", size="large")
    c.text((9.0, 4.05), "g and g go away,", pos="right")
    c.text((9.0, 3.6), "mol is left: yes", pos="right", color=MARK)
    c.segment((0.3, 2.5), (13.1, 2.5), color="muted", width=0.5)
    # multiplied
    c.label((3.0, 1.35), r"10\ \mathrm{g} \times 58.4\ \mathrm{g/mol}", pos="center", size="large")
    c.label((5.7, 1.35), "=", pos="center", size="large")
    c.label((7.3, 1.35), r"584\ \frac{\mathrm{g \cdot g}}{\mathrm{mol}}", pos="center", size="large")
    c.text((9.0, 1.55), "nothing goes away,", pos="right")
    c.text((9.0, 1.1), "and this is not mol: no", pos="right", color=ONE)

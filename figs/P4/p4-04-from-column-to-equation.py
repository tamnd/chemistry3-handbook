"""P4, Chapter 4, fig:ste-column-to-equation. One row of the table becomes one rate equation."""

from _p4_04 import FORWARD, FULL, HIDDEN, page, table

from chb.figlib import figure

ROW = (1, -1, -1)
RATES = (r"k_1[\mathrm{A}]", r"k_{-1}[\mathrm{I}]", r"k_2[\mathrm{I}][\mathrm{B}]")


@figure("p4-04-from-column-to-equation", size=(FULL, 1.6), kind="mechanism",
        alt="The row of I with plus 1, minus 1 and minus 1 under the three rates. From each box an arrow goes down to a term of the equation: the change of I in time is "
            "plus k1 times A, minus k-1 times I, minus k2 times I times B.")
def row_to_equation(c):
    page(c, FULL, 1.6)
    at = table(c, 2.2, 3.85, RATES, ((r"\mathrm{I}", ROW),), first=1.6, cw=2.9, rh=0.75, colors={0: HIDDEN})
    c.label((2.95, 0.7), r"\frac{\mathrm{d}[\mathrm{I}]}{\mathrm{d}t}\ =", pos="center", color=HIDDEN)
    for j, (v, rate) in enumerate(zip(ROW, RATES, strict=True)):
        x, y = at(0, j)
        c.arrow((x, y - 0.5), (x, 1.15), color=FORWARD, width=1.0)
        c.label((x + 0.18, 1.7), r"\times\ \mathrm{rate}", pos="right", gap=0, color="muted")
        c.label((x, 0.7), ("+" if v > 0 else "-") + r"\," + rate, pos="center")

"""P2, Chapter 1, fig:eqp-charge-ledger. Three equations with their charges in two columns: one of them is wrong."""

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch
from chb.figlib.particles import split_charge, total

ALT = ("A table with three rows. First row, Cu + Ag+ gives Cu2+ + Ag: one plus on the left, two on the right, so it is "
       "wrong. Second row, Cu + 2 Ag+ gives Cu2+ + 2 Ag: two plus on each side. Third row, C6H8O7 + 3 HCO3- gives "
       "C6H5O7 3- + 3 CO2 + 3 H2O: three minus on each side.")

ROWS = [({"Cu": 1, "Ag+": 1}, {"Cu^2+": 1, "Ag": 1}), ({"Cu": 1, "Ag+": 2}, {"Cu^2+": 1, "Ag": 2}),
        ({"C6H8O7": 1, "HCO3-": 3}, {"C6H5O7^3-": 1, "CO2": 3, "H2O": 3})]
PLUS, MINUS = ch.role("positive"), ch.role("negative")


def signs(c, x, y, q):
    """The charge q as |q| discs in a row with the middle at x."""
    n = abs(q)
    for i in range(n):
        p = (x + 0.62 * (i - (n - 1) / 2), y)
        colour = PLUS if q > 0 else MINUS
        c.circle(p, 0.25, color=colour, fill=tint(colour, 0.8), width=0.9)
        c.segment((p[0] - 0.13, y), (p[0] + 0.13, y), color=colour, width=1.3)
        if q > 0:
            c.segment((p[0], y - 0.13), (p[0], y + 0.13), color=colour, width=1.3)


@figure("p2-01-charge-ledger", size=(FULL, 2.15), alt=ALT, kind="drawing")
def charge_ledger(c):
    xl, xr, xe = 9.9, 12.5, 14.9
    for x, words in ((xl, "left"), (xr, "right"), (xe, "charge")):
        c.text((x, 0.95 + 0.06 * (words == "left")), words)
    c.text((0, 0.95), "equation", pos="right", gap=0)
    c.segment((0, 0.5), (15.9, 0.5), width=0.8)
    for i, (a, b) in enumerate(ROWS):
        y = -0.2 - 1.05 * i
        (na, qa), (nb, qb) = total(a), total(b)
        assert na == nb and (qa == qb) == (i > 0)
        assert sum(split_charge(s)[1] * n for s, n in a.items()) == qa
        c.label((0, y), f"{ch.terms(a)} \\rightarrow {ch.terms(b)}", pos="right", gap=0)
        signs(c, xl, y, qa)
        signs(c, xr, y, qb)
        c.label((xe, y), f"{qa:+d}" + (" = " if qa == qb else " \\neq ") + f"{qb:+d}")
        c.segment((0, y - 0.52), (15.9, y - 0.52), color="light", width=0.6)

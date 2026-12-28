"""Which faults a crystal makes by itself: a table of cost and choice."""

from _m2_vac import *


@figure("m2-09-what-can-be-in-balance", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A table with three faults. A point costs a few electronvolt once, can lie on each place of the crystal, and is there in balance at each temperature. A line costs more with each step of its length, has little choice for all of it, and is not there in balance. A border costs more with each piece of its area, has little choice, and is not there in balance.")
def balance(c):
    page(c, FULL, 1.75)
    table(c, 0.15, 4.2, (2.0, 4.3, 4.5, 2.4), (
        ("fault", "cost", "choice", "in balance?"),
        ("point", "a few eV, once", "each place of the crystal", "+"),
        ("line", "grows with its length", "little for each step", "-"),
        ("border", "grows with its area", "little for each piece", "-")), line=0.92, lefts=(0, 1, 2))

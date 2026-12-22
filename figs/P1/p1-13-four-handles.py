"""P1, Chapter 13, fig:gas-four-handles. One gas and four changes: push, heat, add, and heat with the lid fixed."""

from _p1_13 import PUSH

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

# the title, what is held, and n, T, p, V as multiples of the start
STATES = (("start", "", 1, 1, 1, 1), ("push", r"n,\ T", 1, 1, 2, 0.5), ("heat", r"n,\ p", 1, 2, 1, 2),
          ("add gas", r"T,\ p", 2, 1, 1, 2), ("heat, lid fixed", r"n,\ V", 1, 2, 2, 1))
assert all(abs(p * V - n * T) < 1e-12 for _, _, n, T, p, V in STATES)


def times(q, k):
    return rf"{q}" if k == 1 else (rf"2{q}" if k == 2 else rf"\tfrac{{1}}{{2}}{q}")


@figure("p1-13-four-handles", size=(FULL, 3.0), kind="map",
        alt="Five cylinders with a piston. The start has 6 molecules at p, V, n and T. A push to 2p halves the volume. "
            "Heating to 2T at the same pressure doubles the volume. Twice the gas, 12 molecules, doubles the volume. "
            "Heating to 2T with the lid fixed doubles the pressure.")
def four_handles(c):
    for i, (name, held, n, T, p, V) in enumerate(STATES):
        x = 6.5 * i
        ch.fill(c, ch.piston(c, x, 0, x + 4.6, 8.0, 3.6 * V), {"N2": 6 * n}, r=0.26, seed=3 + i, show="mark")
        if name == "heat, lid fixed":
            for s in (0, 4.6):
                c.segment((x + s - 0.35, 3.98), (x + s + 0.35, 3.98), width=2.2)
        c.text((x + 2.3, 9.6), name)
        for j, (q, k) in enumerate((("p", p), ("V", V), ("n", n), ("T", T))):
            c.label((x + 2.3, -1.1 - 1.25 * j), times(q, k), pos="center", color="ink" if k == 1 else PUSH)
        if held:
            c.label((x + 2.3, -6.5), rf"{held}\ \mathrm{{held}}", pos="center", color="muted")

"""S14, Chapter 4, fig:shr-lewis-in-four-steps. Four molecules, and the electrons that are left after each step."""

from _s14 import table
from _s14_04 import AMMONIA, HF, METHANE, WATER, draw, page
from chb.figlib import FULL, figure

HIGH = [1.95, 1.5, 1.25, 0.9]


def left(d):
    """The electrons in the hand after each step, as the rule of the section says it."""
    n = [d.brought, d.brought - 2 * len(d.bonds)]
    edge = [i for i, a in enumerate(d.atoms) if a[0] != "H" and sum(i in b for b in d.bonds) == 1]
    n.append(n[1] - sum(d.lone[i] for i in edge))
    n.append(n[2] - sum(d.lone) + sum(d.lone[i] for i in edge))
    assert n[3] == 0
    return n


ROWS = [(METHANE, (0, 0), 0.7), (AMMONIA, (0, 0.25), 0.78), (WATER, (0, 0.18), 0.82), (HF, (-0.42, 0), 0.84)]
assert [left(d) for d, _, _ in ROWS] == [[8, 0, 0, 0], [8, 2, 2, 0], [8, 4, 4, 0], [8, 6, 0, 0]]


@figure("s14-04-lewis-in-four-steps", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="A table with four rows. After count, join, fill the outside and fill the middle the electrons left are: methane 8, 0, 0, 0; "
            "ammonia 8, 2, 2, 0; water 8, 4, 4, 0; hydrogen fluoride 8, 6, 0, 0. The last column has the finished drawings.")
def four_molecules(c):
    page(c, FULL, 2.5)
    cells = []
    for d, (dx, dy), bond in ROWS:
        def cell(c, x, y, d=d, dx=dx, dy=dy, bond=bond):
            draw(c, d, (x + dx, y + dy), bond=bond)
        cells.append([str(n) for n in left(d)] + [cell])
    names = [r"$\mathrm{CH_4}$", r"$\mathrm{NH_3}$", r"$\mathrm{H_2O}$", r"$\mathrm{HF}$"]
    table(c, 0.1, 6.25, [1.5, 1.75, 1.75, 2.5, 2.5, 3.2], [[n, *r] for n, r in zip(names, cells, strict=True)],
          heads=["", "1. Count", "2. Join", "3. Outside", "4. Middle", "Drawing"], high=HIGH)

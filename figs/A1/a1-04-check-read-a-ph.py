"""A1, Chapter 4, fig:spc-check-read-a-ph. The diagram of an acid HA with one proton, without its constant."""

from _a1_04 import LINE, STRUT, page, solve
from _a1_04_lines import HA, OH, OX, WATER, A, species, water

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

PK, CT, LOW = (7.5,), 0.010, -8
assert abs(solve([(PK, CT, 0)]) - 4.75) < 0.01 and abs(solve([(PK, CT, 0)], CT) - 9.75) < 0.01
assert abs(solve([(PK, CT / 10, 0)]) - 5.25) < 0.01 and abs(solve([(PK, CT / 10, 0)], CT / 10) - 9.25) < 0.02


@figure("a1-04-check-read-a-ph", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The logarithm of the concentration from -8 to 0 against the pH from 0 to 14, with a line for each unit. HA is level at -2 and falls after a corner at pH 7.5. "
            "The ion rises to the same corner and is level after it. The falling line of H3O+ and the rising line of OH- cross at pH 7.")
def lines(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (0, 14), (LOW, 0), box=(1.35, 1.05, 13.1, 6.75))
    c.text((0.1, 7.2), STRUT + "logarithm of the concentration in mol/L", pos="right", color="mutedtext")
    f.axes("", "", "", "", xticks=range(15), yticks=range(LOW, 1), yticklabels=[f"${y}$" for y in range(LOW, 1)], grid=True)
    water(f, c, 0, 14, LOW, 1.8)
    species(f, PK, CT, 0, 0, 14, LOW, 2.4, color=LINE[0])
    species(f, PK, CT, 1, 0, 14, LOW, 2.4, color=LINE[3])
    for x, y, words, ink in ((4.5, -1.5, HA, "#4F74C4"), (11.5, -1.5, A, LINE[3]), (0.55, -1.5, OX, WATER), (13.45, -1.5, OH, WATER)):
        c.text(f(x, y), STRUT + words, color=ink)
    c.text((7.2, 0.25), "pH", color="mutedtext")

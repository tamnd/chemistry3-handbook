"""F1, Chapter 3, fig:bal-machine. The table times a column gives the excess of each element: a guess with 4 and one with 5 molecules of oxygen."""

from _f1_03 import FLAME, GREEN, PROPANE, RED, excess, grid

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("f1-03-machine", size=(FULL, 2.55), kind="drawing",
        alt="The atom table of propane, oxygen, carbon dioxide and water stands beside a column. With the column -1, -4, 3, 4 the result is 0 for "
            "carbon, 0 for hydrogen and 2 for oxygen. With -1, -5, 3, 4 all three are 0. The row of oxygen is written out: 0 and -8 and 6 and 4.")
def machine(c):
    for k, n in enumerate((4, 5)):
        x0, nu = 11.0 * k, (-1, -n, 3, 4)
        e = excess(PROPANE, nu)
        assert e == [0, 0, 10 - 2 * n]
        col = RED if e[2] else GREEN
        grid(c, (x0 + 1.4, 5.3), PROPANE, dx=1.0, dy=0.85, heads=[ch.tex(s) for s in FLAME], names=[r"\mathrm{C}", r"\mathrm{H}", r"\mathrm{O}"],
             shade={(2, j): col for j in range(4)}, head_gap=0.95, size="small")
        grid(c, (x0 + 6.35, 5.72), [[v] for v in nu], dy=0.85, shade={(i, 0): col for i in range(4)}, size="small")
        c.label((x0 + 7.4, 4.45), "=", pos="center")
        grid(c, (x0 + 8.4, 5.3), [[v] for v in e], dy=0.85, shade={(2, 0): col}, ink={(2, 0): col}, size="small")
        c.label((x0 + 4.4, 1.7), rf"0\cdot(-1) + 2\cdot(-{n}) + 2\cdot 3 + 1\cdot 4 = {e[2]}", pos="center", color=col)
        c.text((x0 + 4.4, 0.75), ("two oxygen atoms too many", "balanced")[k], pos="center", color=col)
    c.view(-0.4, 20.6, 0.2, 7.3)

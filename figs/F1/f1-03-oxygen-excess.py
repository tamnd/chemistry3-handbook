"""F1, Chapter 3, fig:bal-oxygen-excess. The oxygen of the propane flame, atom by atom, for the guess of four and for five molecules."""

from _f1_03 import GREEN, PROPANE, RED, excess

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"   # dark mode of the site keeps them


@figure("f1-03-oxygen-excess", size=(FULL, 2.0), kind="particles",
        alt="Two rows. With four oxygen molecules 8 oxygen atoms go in, and 10 come out in three carbon dioxide and four water, an excess of 2. With "
            "five oxygen molecules 10 atoms go in and 10 come out, an excess of 0.")
def oxygen_excess(c):
    c.text((3.7, 7.1), "in", pos="center")
    c.text((12.6, 7.1), "out", pos="center")
    for i, n in enumerate((4, 5)):
        y = 5.2 - 3.4 * i
        for k in range(n):
            ch.molecule(c, (0.7 + 1.5 * k, y), "O2", r=0.36)
        c.arrow((7.9, y), (8.9, y), width=1.1)
        for k in range(3):
            ch.molecule(c, (10.0 + 1.85 * k, y + 0.55), "CO2", r=0.36)
        for k in range(4):
            ch.molecule(c, (9.8 + 1.35 * k, y - 0.6), "H2O", r=0.36)
        e = excess(PROPANE, (-1, -n, 3, 4))[2]
        assert e == 10 - 2 * n
        c.label((16.2, y + 0.4), rf"6 + 4 - {2 * n} = {e}", pos="right", gap=0)
        c.text((16.2, y - 0.5), "2 atoms too many" if e else "nothing left over", pos="right", gap=0, color=RED if e else GREEN)
        c.text((3.7, y - 1.05), f"{2 * n} atoms", pos="center", color="muted")
    c.view(-0.2, 20.8, -0.4, 7.5)

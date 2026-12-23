"""S13, Chapter 10, fig:tre-both-sides-aluminium. Aluminium oxide stands between: it reacts with an acid and with a strong base."""

from _s13 import page
from _s13_10 import JUICE
from _s13_tags import box

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s13-10-both-sides-aluminium", size=(FULL, 1.9), kind="drawing",
        alt="In the middle stands aluminium oxide, Al2O3. An arrow to the left, with an acid, leads to a salt with the ion Al3+ and water. An arrow to the right, "
            "with a strong base, leads to a salt in which aluminium is in the minus ion. Below, with water nothing happens.")
def both(c):
    page(c, FULL, 1.9)
    m = 6.73
    box(c, m, 2.9, 2.5, 1.2, ["aluminium", "oxide"], colour="#475569", strong=True)
    box(c, 1.9, 2.9, 3.3, 1.2, ["a salt with", r"$\mathrm{Al^{3+}}$, and water"], colour=JUICE[1])
    box(c, 11.56, 2.9, 3.3, 1.2, ["a salt with aluminium", "in the minus ion"], colour=JUICE[10])
    c.arrow((5.4, 2.9), (3.65, 2.9), width=1.1)
    c.arrow((8.06, 2.9), (9.81, 2.9), width=1.1)
    c.text((4.5, 3.75), "with an acid", pos="center")
    c.text((8.95, 3.75), "with a strong base", pos="center")
    c.arrow((m, 2.2), (m, 1.35), width=1.1, color="muted")
    c.text((m, 0.95), "with water: nothing", pos="center", color="mutedtext")

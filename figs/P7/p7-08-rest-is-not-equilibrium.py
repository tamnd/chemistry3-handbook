"""P7, Chapter 8, fig:wal-rest-is-not-equilibrium. Donnan and Goldman side by side."""

from _p7 import page
from _p7_08 import grid

from chb.figlib import FULL, figure


@figure("p7-08-rest-is-not-equilibrium", size=(FULL, 2.5), kind="drawing",
        alt="A table with the columns gel in salt water and cell at rest. What is zero: the flow of each ion; only the sum of the flows of charge. What "
            "chooses: charges that cannot leave; how easily each ion crosses. What it costs: nothing; fuel, all the time. After a year with the lid "
            "closed: the same voltage; no voltage.")
def rest(c):
    page(c, FULL, 2.5)
    grid(c, 0.25, 6.0, (3.55, 4.6, 4.8), [
        ["", "gel in salt water", "cell at rest"],
        ["What is zero?", "the flow of each ion", "only the sum of the flows"],
        ["What chooses?", "charges that stay", "how easily each ion crosses"],
        ["What does it cost?", "nothing", "fuel, all the time"],
        ["A year without help?", "the same voltage", "no voltage left"],
        ["Whose equation?", "Donnan", "Goldman"],
    ], h=0.9, left=3)

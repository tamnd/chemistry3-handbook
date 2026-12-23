"""E1, Chapter 6, fig:pan-made. Three sorts of substances with fluorine, and where they are when the pan is in the kitchen."""

from _e1 import page

from chb.figlib import FULL, figure
from chb.figlib.table import Table

ROWS = [["PTFE, long chains", "the coating itself", "on the pan, as a solid"],
        ["small helpers", "making the chains", "traces, bound or gone after baking"],
        ["pieces of broken chains", "nothing: heat makes them", "in the air, if the pan is too hot"]]


@figure("e1-06-made-with-and-made-of", size=(FULL, 1.4), kind="drawing",
        alt="A table with three rows. PTFE with its long chains is the coating itself; it is on the pan, as a solid. Small helpers "
            "served in the making of the chains; traces are left, bound or gone after baking. Pieces of broken chains are made by heat; they "
            "are in the air only when the pan is too hot.")
def made(c):
    page(c, FULL, 1.4)
    Table(c, ROWS, head=["substance", "used for", "where you find it"], widths=[3.6, 3.8, 5.4], height=0.64, at=(0.08, 3.3))

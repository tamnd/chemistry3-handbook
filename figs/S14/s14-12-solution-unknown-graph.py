"""S14, Chapter 12, fig:des-solution-unknown-graph. The three heating curves with their names."""

from _s14_12 import page
from _s14_12_curves import draw

from chb.figlib import FULL, figure


@figure("s14-12-solution-unknown-graph", size=(FULL, 2.1), kind="graph",
        alt="The three graphs of the problem with names. Graph 1 is naphthalene, small molecules, melting at 80 and boiling at 218 degrees Celsius. Graph 2 is table salt, ions, melting at 801 "
            "degrees. Graph 3 is polystyrene, long molecules, which softens near 100 degrees and has no melting point.")
def curves(c):
    page(c, FULL, 2.1)
    draw(c, names=True)

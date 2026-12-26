"""O3, Chapter 5, fig:hid-problem-three-laws. Three sets of runs, with no curve through them."""

from _o3_05 import page, three_laws

from chb.figlib import FULL, figure


@figure("o3-05-problem-three-laws", size=(FULL, 2.2), kind="graph",
        alt="Three sets of points against the concentration of B from 0 to 0.10 mol per litre. Set U is level at 1.5. Set V rises and bends towards 3.2. Set W rises on a line to 3.0.")
def views(c):
    page(c, FULL, 2.2)
    three_laws(c, False)

"""Q2, Chapter 10, fig:irn-heap. The thirteen misfits as a heap of blocks."""

from _q2_10 import FULL, heap, page

from chb.figlib import figure


@figure("q2-10-errors-on-known-molecules", size=(FULL, 2.6), kind="graph",
        alt="A heap of thirteen blocks over a scale of the misfit in ppm. Most blocks lie within a few ppm of zero.")
def fig(c):
    page(c, FULL, 2.6)
    heap(c, 1.35, 0.62, names=True)

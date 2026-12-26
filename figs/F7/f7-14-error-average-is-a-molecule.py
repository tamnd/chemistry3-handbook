"""F7, Chapter 14, fig:flx-error-mean. The mean of two pictures that is no picture."""

from _f7_14 import BLUE, LONG, ORANGE, RIGHT, RING, WRONG, cross, five, hook, page

from chb.figlib import FULL, figure

MEAN = (2 * LONG + 3 * RING) / 5


@figure("f7-14-error-average-is-a-molecule", size=(FULL, 2.7), kind="molecule-3d",
        alt="Left, with a red cross: a drawing of phosphorus pentafluoride with five equal bonds of 1.55 angstroms and five balls of the same colour. Right, with a green hook: the measured shape, with two bonds of 1.58 and three of 1.53 angstroms and two colours of balls.")
def mean(c):
    page(c, FULL, 2.7)
    assert f"{MEAN:.2f}" == "1.55"
    v = (24, 16, 1.15)
    same = [(0, 0, MEAN), (0, 0, -MEAN), (MEAN, 0, 0), (-MEAN / 2, MEAN * 0.866, 0), (-MEAN / 2, -MEAN * 0.866, 0)]
    five(c, (*v, (3.1, 4.05)), places=same, fills=("#D8DDE4",) * 5, order=("F",) * 5, r=0.31)
    five(c, (*v, (10.3, 4.05)), fills=(ORANGE, ORANGE, BLUE, BLUE, BLUE), order=("F",) * 5, r=0.31)
    c.text((3.1, 1.2), "five bonds of 1.55 Å", size="small")
    c.text((3.1, 0.6), "at no time", size="small", color=WRONG)
    c.text((10.3, 1.2), "two of 1.58 Å and three of 1.53 Å", size="small")
    c.text((10.3, 0.6), "each form at rest", size="small", color=RIGHT)
    cross(c, (0.6, 6.2))
    hook(c, (7.8, 6.2))

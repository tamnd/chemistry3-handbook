"""F2, Chapter 8, fig:dis-partage. Berthelot and Jungfleisch 1872, pages 400 and 407: what a substance has in one layer against what it has in the other."""

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ACID = ((42.4, 7.1), (43.8, 7.4), (47.4, 7.9), (18.8, 3.4), (16.2, 3.0))     # mL of baryta for 10 mL of water, of ether
IODINE = ((4.1, 1.74), (3.2, 1.29), (1.6, 0.66), (1.0, 0.41), (0.17, 0.076))  # mg in 10 mL of water, g in 10 mL of carbon disulfide
assert all(5.3 < a / b < 6.1 for a, b in ACID) and all(400 < 1000 * b / a < 450 for a, b in IODINE)


@figure("f2-08-partage-1872", size=(FULL, 2.4), panels=2, share=False, kind="graph",
        alt="Two graphs with points on straight lines through zero. Left, succinic acid: five points from 16 to 47 units in water, with a sixth as much in ether. "
            "Right, iodine: five points from 0.17 to 4.1 milligrams in water, with about 410 times as much in carbon disulfide.")
def partage(a, b):
    f = ph.Frame(a, (0, 54), (0, 10), box=(0, 0, 4.7, 3.7))
    f.axes("", "", "", "", xticks=(0, 20, 40), yticks=(0, 5, 10), xticklabels=("0", "20", "40"), yticklabels=("0", "5", "10"))
    a.segment(f(0, 0), f(52, 52 / 5.9), color="muted", width=0.8)
    for x, y in ACID:
        a.circle(f(x, y), 0.1, fill="series1", color="series1")
    a.text(f(0, 10) + (0.15, 0.25), "in ether", pos="right")
    a.text(f(54, 0) + (0, -0.75), "in water", pos="left")
    a.caption = "succinic acid"
    f = ph.Frame(b, (0, 4.9), (0, 2.1), box=(0, 0, 4.7, 3.7))
    f.axes("", "", "", "", xticks=(0, 2, 4), yticks=(0, 1, 2), xticklabels=("0", "2", "4"), yticklabels=("0", "1", "2"))
    b.segment(f(0, 0), f(4.8, 4.8 * 0.413), color="muted", width=0.8)
    for x, y in IODINE:
        b.circle(f(x, y), 0.1, fill="series2", color="series2")
    b.text(f(0, 2.1) + (0.15, 0.25), "in carbon disulfide, g", pos="right")
    b.text(f(4.9, 0) + (0, -0.75), "in water, mg", pos="left")
    b.caption = "iodine"

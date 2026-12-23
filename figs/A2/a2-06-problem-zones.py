"""A2, Chapter 6, fig:cnm-ester. The list of phenyl ethanoate (PubChem) as lines of one height, without its name."""

from _a2 import page
from _a2_06 import even, tags

from chb.figlib import FULL, figure

H = 1.5
LINES = (169.53, 150.67, 129.43, 125.84, 121.57, 21.16)


@figure("a2-06-problem-zones", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Six lines of one height on a ruler from 220 to 0 ppm, at 169.53, 150.67, 129.43, 125.84, 121.57 and 21.16.")
def zones(c):
    page(c, FULL, H)
    s = even(c, (0.4, 13.06, 1.15, 2.6), LINES, 1.0, mark=False)
    tags(s, LINES, 1.0, [f"{v:.2f}" for v in LINES], up=0.6, gap=1.12)

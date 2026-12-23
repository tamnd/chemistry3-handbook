"""A2, Chapter 6, fig:cnm-tube. The measured lists of 1,2- and 1,4-dimethylbenzene (records 526 and 834 of the BMRB) put together, all lines at one height."""

from _a2 import page
from _a2_06 import ORTHO, PARA, even, tags

from chb.figlib import FULL, figure

H = 1.6
LINES = sorted((*ORTHO, *PARA), reverse=True)
assert LINES == [136.51, 134.70, 129.58, 128.92, 125.78, 20.98, 19.75]


@figure("a2-06-problem-two-in-a-tube", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Seven lines of one height on a ruler from 160 to 0 ppm, at 136.51, 134.70, 129.58, 128.92, 125.78, 20.98 and 19.75.")
def tube(c):
    page(c, FULL, H)
    s = even(c, (0.4, 13.06, 1.15, 2.75), LINES, 1.0, ticks=(150, 100, 50, 0), left=165, mark=False)
    tags(s, LINES, 1.0, [f"{v:.2f}" for v in LINES], up=0.65, gap=1.12)

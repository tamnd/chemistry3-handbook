"""A2, Chapter 6, fig:cnm-check-zone. Five measured lines on one ruler: 192.1 (file 2), 169.53 (phenyl ethanoate, PubChem), 134.70 and 20.98
(1,4-dimethylbenzene, record 834 of the BMRB) and 73.51 (linalool, record 1138). All at one height."""

from _a2 import page
from _a2_06 import even, tags

from chb.figlib import FULL, figure

H = 1.5
LINES = (192.1, 169.53, 134.70, 73.51, 20.98)


@figure("a2-06-check-zone", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Five lines of one height on a ruler from 220 to 0 ppm, at 192.1, 169.53, 134.70, 73.51 and 20.98.")
def check_zone(c):
    page(c, FULL, H)
    s = even(c, (0.4, 13.06, 1.15, 2.6), LINES, 1.0, mark=False)
    tags(s, LINES, 1.0, ["192.1", "169.53", "134.70", "73.51", "20.98"], up=0.6)

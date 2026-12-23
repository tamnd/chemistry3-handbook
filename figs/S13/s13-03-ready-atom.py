"""S13, Chapter 3, fig:zed-ready-atom. An atom of lithium with its nucleus, its electrons and its symbol."""

from _s13 import page
from _s13_03 import atom
from _s13_tags import part

from chb.figlib import FULL, figure


@figure("s13-03-ready-atom", size=(FULL, 1.75), kind="particles",
        alt=("An atom of lithium. In the middle is the nucleus with three plus. Around it are three electrons, two on the inner ring "
             "and one on the outer ring. Beside it stands the symbol Li, and the sum of the charges is zero."))
def ready(c):
    page(c, FULL, 1.75)
    x, y = 6.2, 2.2
    atom(c, x, y, 3, (2, 1), first=0.8, step=0.75, r=0.14, nucleus=0.36)
    part(c, (x - 0.25, y - 0.1), "the nucleus, with the charge +3", (3.4, 1.2), gap=0.15)
    part(c, (x + 0.0, y + 1.55), "an electron, with the charge −1", (8.3, 3.6), gap=0.2)
    c.label((10.4, 2.1), r"\mathrm{Li}", pos="center", size="Large")
    c.text((10.4, 1.4), "its symbol", pos="center", color="mutedtext")
    c.text((x, 0.2), "+3 and three times −1 make 0", pos="center", color="mutedtext")

"""S13, Chapter 7, fig:roo-sign-with-three-faults. The famous sign with three red marks."""

from _s13 import PROTON, page
from _s13_07 import sign

from chb.figlib import FULL, figure

FAULTS = (("Tracks", "No experiment showed one."), ("Sizes", "The nucleus is far too large."), ("Arms", "Between them the sign is empty."))


@figure("s13-07-sign-with-three-faults", size=(FULL, 2.3), kind="drawing",
        alt="The famous sign with three red rings and numbers. 1 marks a track: no experiment showed one. 2 marks the ball in the "
            "middle: the nucleus is far too large. 3 marks the gap between two arms: between the arms the sign is empty.")
def faults(c):
    page(c, FULL, 2.3)
    x, y = 3.1, 2.95
    sign(c, x, y, a=2.55, nucleus=0.4, ball=0.2)
    marks = ((x + 0.55, y + 2.05, 0.4), (x, y, 0.62), (x + 1.42, y - 2.25, 0.5))
    for k, ((u, v, r), (word, why)) in enumerate(zip(marks, FAULTS, strict=True)):
        h = 4.75 - 1.75 * k
        c.circle((u, v), r, color=PROTON, width=1.8, layer=4)
        c.segment((u + r, v), (6.75, h), color=PROTON, width=0.7, layer=4)
        c.circle((7.05, h), 0.3, color=PROTON, fill=PROTON, width=0.5, layer=4)
        c.label((7.05, h), str(k + 1), pos="center", color="white", tick=True)
        c.text((7.5, h + 0.24), rf"\textbf{{{word}}}", pos="right")
        c.text((7.5, h - 0.26), why, pos="right")

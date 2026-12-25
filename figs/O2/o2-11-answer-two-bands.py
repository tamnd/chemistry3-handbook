"""O2, Chapter 11, fig:dzn-answer-bands. The dye without the proton, and with it in two drawings."""

from _o2 import page
from _o2_11 import OUT, RED, bridge, heading, panel, plus, same, say, tint

from chb.figlib import FULL, figure

H = 2.9
B = 0.5


@figure("o2-11-answer-two-bands", size=(FULL, H), aspect="auto", kind="structure",
        alt="Above, without the proton: two rings with N=N between them and N(CH3)2 at one end. Below, with the proton: the same molecule with H on the nitrogen atom next to the plain ring, in two drawings. In the first the bridge is N=N and this nitrogen atom has the plus. "
            "In the second the bridge has a single bond, the ring on the left has two double bonds inside and one at each end, and the nitrogen atom of N(CH3)2 has the plus.")
def forms(c):
    page(c, FULL, H)
    panel(c, 0.05, 4.4, 13.35, 7.3, "#A16207", tint("#F2C230", 0.85), 0.9)
    panel(c, 0.05, 0.1, 13.35, 4.15, RED, tint(RED, 0.94), 0.9)
    r, *_ = bridge(c, 5.6, 5.55, B)
    r.guest(5, "N(CH3)2", OUT, side="left")
    heading(c, 11.3, 5.95, "without the proton")
    say(c, 11.3, 5.5, "yellow, 458 nm")
    r, _, _, m = bridge(c, 2.2, 1.65, B, proton=True)
    r.guest(5, "N(CH3)2", OUT, side="left")
    plus(c, m + (0.22, -0.17))
    same(c, 6.75, 2.1, 0.6)
    r, *_ = bridge(c, 9.2, 1.65, B, quinone=True, proton=True)
    p = r.guest(5, "N(CH3)2", OUT, side="left", double=True)
    plus(c, p + (0.02, 0.3))
    heading(c, 0.3, 3.75, "with the proton", pos="right")
    say(c, 3.35, 3.75, "red, 510 nm", pos="right")

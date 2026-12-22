"""P1, Chapter 1, fig:ato-two-readings-of-water. One analysis of water, read as HO and as H2O."""

from _p1_01 import ATOM

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

SHARE = ATOM["O"] / (2 * ATOM["H"])
assert f"{SHARE:.2f}" == "7.94" and f"{2 * SHARE:.1f}" == "15.9"


@figure("p1-01-two-readings-of-water", size=(FULL, 1.95), kind="particles",
        alt="Above, the measured fact: 1 g of hydrogen goes with 7.94 g of oxygen. Below on the left the reading of Dalton, "
            "one atom of each, so an atom of oxygen is 7.94 times as heavy as one of hydrogen. On the right two atoms of "
            "hydrogen for one of oxygen, so an atom of oxygen is 15.9 times as heavy.")
def two_readings(c):
    c.rounded_rect(3.4, 4.1, 15.6, 5.0, 0.15, width=0.8)
    c.text((9.5, 4.55), "weighed: 1 g of hydrogen goes with 7.94 g of oxygen")
    for x, words, answer in ((4.0, "one for one", "O is 7.94 times as heavy as H"),
                             (15.0, "two for one", "O is 15.9 times as heavy as H")):
        c.arrow((9.5 + (x - 9.5) * 0.3, 4.0), (9.5 + (x - 9.5) * 0.62, 3.0))
        ch.atom(c, (x, 1.75), "O", r=0.62, show="mark")
        if x < 9:
            ch.atom(c, (x + 0.98, 1.75), "H", r=0.36, show="mark")
        else:
            for s in (-1, 1):
                ch.atom(c, (x + 0.78 * s, 1.15), "H", r=0.36, show="mark")
        c.text((x, 2.85), words)
        c.text((x, 0.35), answer)

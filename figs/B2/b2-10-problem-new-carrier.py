"""B2, Chapter 10, fig:rsp-new-carrier. The ladder with a rung for the invented carrier W."""

from _b2_10 import AIR, CYT, ELECTRON, LABEL, NAD, Q, SMALL, Scale, oxygen, page, say, volts, volts_axis, water
from chb.figlib import FULL, figure

H = 2.8


@figure("b2-10-problem-new-carrier", size=(FULL, H), kind="graph",
        alt="An upright scale of volts with minus 0.4 at the top. Four rungs in blue: NADH at minus 0.32, Q at plus 0.07, cytochrome c at plus 0.25 "
            "and oxygen at plus 0.82. A dashed rung far to the side bears the name W and stands at plus 0.10 V.")
def draw(c):
    page(c, FULL, H)
    s = Scale(0.55, 6.1, -0.4, 0.9)
    volts_axis(c, s, 1.5, (-0.4, -0.2, 0, 0.2, 0.4, 0.6, 0.8))
    for x0, e, w in ((2.0, NAD, "NADH"), (4.3, Q, "Q"), (6.6, CYT, r"cytochrome \textit{c}"), (8.9, AIR, "oxygen, water")):
        c.segment((x0, s(e)), (x0 + 1.9, s(e)), color=ELECTRON, width=2.6)
        say(c, x0 + 0.95, s(e) - 0.32, w)
        say(c, x0 + 0.95, s(e) + 0.27, volts(e), color=ELECTRON, size=SMALL)
    c.segment((11.2, s(0.10)), (13.1, s(0.10)), color=LABEL, width=2.6, dash="dashed")
    say(c, 12.15, s(0.10) + 0.3, volts(0.10), color=LABEL, size=SMALL)
    say(c, 12.15, s(0.10) - 0.32, r"\textbf{W}, invented", color=LABEL)

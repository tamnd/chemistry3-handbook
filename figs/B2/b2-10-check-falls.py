"""B2, Chapter 10, fig:rsp-check-falls. Three carriers and a taker on a scale."""

from _b2_10 import ELECTRON, OXYGEN, Scale, page, say, volts, volts_axis
from chb.figlib import BACK, FULL, figure

H = 2.7


@figure("b2-10-check-falls", size=(FULL, H), kind="graph",
        alt="An upright scale of volts, minus 0.4 at the top. Three carriers stand on it in no order: Y at 0.00 V, Z at plus 0.35 V and X at minus "
            "0.20 V. A taker T stands at plus 0.50 V. No arrows are drawn.")
def draw(c):
    page(c, FULL, H)
    s = Scale(0.7, 5.75, -0.4, 0.6)
    volts_axis(c, s, 1.6, (-0.4, -0.2, 0, 0.2, 0.4, 0.6), "V")
    for x, e, w in ((3.4, 0.0, "Y"), (6.0, 0.35, "Z"), (8.6, -0.2, "X"), (11.2, 0.5, "T")):
        c.segment((1.65, s(e)), (x - 0.7, s(e)), color="light", width=0.6, dash="dashed", layer=BACK)
        c.segment((x - 0.7, s(e)), (x + 0.7, s(e)), color=OXYGEN if w == "T" else ELECTRON, width=2.6)
        say(c, x, s(e) + 0.3, r"\textbf{" + w + "}")
        say(c, x, s(e) - 0.3, volts(e) if e else "0.00 V")
    say(c, 11.2, 5.7, "T takes the electrons", color=OXYGEN)
    say(c, 11.2, 5.25, "at the end", color=OXYGEN)

"""P4, Chapter 14, fig:osc-down-the-hill. A model of a closed vessel: the Gibbs energy only falls while two hidden substances swing."""

from _p4_14 import BRAKE, FORWARD, FULL, HIDDEN, closed, column, frame, gibbs, page, trace

from chb.figlib import figure

RUN = closed(120)
T = column(RUN, 0)
G = [gibbs(r[1:]) for r in RUN]
assert all(b < a for a, b in zip(G, G[1:])) and f"{G[0]:.2f} {G[-1]:.2f}" == "-0.61 -17.26"


@figure("p4-14-down-the-hill-with-waves", size=(FULL, 3.0), kind="graph",
        alt="Two graphs over one time axis from 0 to 120. The lower one has the Gibbs energy: a curve that falls the whole time, from near 0 to minus "
            "17 units of RT. The upper one has two hidden substances X and Y: both swing about ten times, one after the other, and the swings get slower.")
def hill(c):
    page(c, FULL, 3.0)
    f = frame(c, (0, 120), (0, 0.035), (1.5, 4.0, 12.6, 6.7))
    f.axes("", "", "", "", xticks=(0, 40, 80, 120), yticks=(0, 0.01, 0.02, 0.03), xticklabels=["", "", "", ""], over=0.2)
    trace(c, f, T, column(RUN, 3), color=BRAKE)
    trace(c, f, T, column(RUN, 2), color=HIDDEN, width=1.5)
    c.label(f(113.8, 0.0165), "\\mathrm{X}", color=HIDDEN, pos="center")
    c.label(f(5.5, 0.0315), "\\mathrm{Y}", color=BRAKE, pos="center")
    c.text((1.5, 7.2), "hidden substances, parts of the start", pos="right", gap=0, color="muted")
    g = frame(c, (0, 120), (-20, 0), (1.5, 0.95, 12.6, 3.1))
    g.axes("t", "", "1/k_1", "", xticks=(0, 40, 80, 120), yticks=(-20, -10, 0), over=0.2)
    trace(c, g, T, G, color=FORWARD, width=1.6)
    c.text((12.6, 2.85), "Gibbs energy, in units of RT", pos="left", gap=0, color=FORWARD)

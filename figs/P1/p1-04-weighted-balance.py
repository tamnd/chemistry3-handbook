"""P1, Chapter 4, fig:nuc-weighted-balance. The mean mass of chlorine is the point where a beam balances. 100 counters, one
for each atom."""

from _p1_04 import CL, CL_MEAN, NEG, POS

from chb.figlib import WIDE, figure, tint

S = 4.0         # units of the drawing for one u
LEFT, RIGHT = 0.0, S * (CL[37][0] - CL[35][0])
MID = S * (CL_MEAN - CL[35][0])
assert abs(75.8 * (MID - LEFT) - 24.2 * (RIGHT - MID)) < 1e-9 and f"{MID / S:.2f} {(RIGHT - MID) / S:.2f}" == "0.48 1.51"


def heap(c, x, n, col, row):
    for i in range(n):
        c.circle((x + 0.27 * (i % row - (row - 1) / 2), 0.22 + 0.27 * (i // row)), 0.115, color="ink", width=0.3, fill=col)


@figure("p1-04-weighted-balance", size=(WIDE, 1.75), kind="drawing",
        alt="A beam with 76 counters at its left end, at the mass 34.97 u, and 24 counters at the right end, at 36.97 u. It "
            "balances on a wedge at 35.45 u, close to the large heap. The left arm has the length 0.48 u and the right arm "
            "1.51 u.")
def weighted_balance(c):
    c.segment((LEFT - 1.6, 0), (RIGHT + 1.0, 0), color="ink", width=2.0)
    heap(c, LEFT, 76, tint(NEG, 0.45), 11)
    heap(c, RIGHT, 24, NEG, 6)
    c.polygon([(MID, -0.04), (MID - 0.3, -0.6), (MID + 0.3, -0.6)], color="ink", width=0.8, fill=tint(POS, 0.3))
    c.text((LEFT, 1.98), "76 atoms", pos="above", gap=1)
    c.text((RIGHT, 1.17), "24 atoms", pos="above", gap=1)
    for x, name in ((LEFT, "34.97 u"), (RIGHT, "36.97 u")):
        c.segment((x, -0.08), (x, -1.0), color="muted", width=0.6)
        c.text((x, -1.0), name, pos="below", gap=2)
    c.segment((MID, -0.6), (MID, -1.0), color="muted", width=0.6)
    c.text((MID, -1.0), "35.45 u", pos="below", gap=2, color=POS)
    c.arrow((MID, -0.82), (LEFT + 0.02, -0.82), color="muted", width=0.7, both=True)
    c.arrow((MID, -0.82), (RIGHT - 0.02, -0.82), color="muted", width=0.7, both=True)
    c.text(((LEFT + MID) / 2, -0.62), "0.48", pos="center")
    c.text(((RIGHT + MID) / 2, -0.62), "1.51", pos="center")

"""P1, Chapter 13, fig:gas-one-cube-each. The room of one molecule of air as a cube, with the molecule to the same scale."""

from _p1_13 import AIR, MARK, tint

from chb.figlib import WIDE, figure

K, T, P = 1.380649e-23, 298.15, 1e5
EDGE = (K * T / P) ** (1 / 3) * 1e9                     # nm
SIZE = 0.365                                            # nm, U.S. Standard Atmosphere 1976, page 4
assert round(EDGE, 2) == 3.45 and 9 < EDGE / SIZE < 10
DX, DY = 1.35, 0.8


@figure("p1-13-one-cube-each", size=(WIDE, 2.7), kind="drawing",
        alt="A cube with an edge of 3.45 nanometres. One small blue ball, a molecule of 0.365 nanometres, is in it. Along the lower edge "
            "stands a row of nine pale balls of the same size, with a small rest: so many molecules fit side by side.")
def one_cube_each(c):
    e = EDGE
    front = [(0, 0), (e, 0), (e, e), (0, e)]
    back = [(x + DX, y + DY) for x, y in front]
    c.path([back[0], back[1]], color="muted", width=0.7, dash="dashed")
    c.path([back[0], back[3]], color="muted", width=0.7, dash="dashed")
    c.path([front[0], back[0]], color="muted", width=0.7, dash="dashed")
    c.polygon(front, fill="none", width=1.1)
    for i in (1, 2, 3):
        c.segment(front[i], back[i], width=1.1)
    c.path([back[1], back[2], back[3]], width=1.1)
    for k in range(int(e / SIZE)):
        c.circle((SIZE * (k + 0.5), SIZE / 2), SIZE / 2, fill=tint(AIR, 0.88), color="muted", width=0.5)
    c.circle((2.3, 2.45), SIZE / 2, fill=AIR, width=0.6)
    c.arrow((0, -0.3), (e, -0.3), both=True, color=MARK, width=1.0)
    c.text((e / 2, -0.32), "3.45 nm", pos="below", color=MARK, gap=3)
    c.segment((2.5, 2.5), (5.3, 2.5), color="muted", width=0.7)
    c.text((5.3, 2.5), "one molecule", pos="right", gap=3)
    c.text((5.3, 2.12), "0.365 nm wide", pos="right", gap=3)

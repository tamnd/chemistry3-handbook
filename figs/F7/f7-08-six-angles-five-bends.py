"""F7, Chapter 8, fig:wig-six-angles. Methane with four numbers on its hydrogen atoms, and six changes of angles with the sum zero."""

import numpy as np
from _f7 import WRONG, page
from _f7_08 import BEND, METHANE, MODES, STRETCH, ball_and_stick, square

from chb.figlib import FULL, figure

PAIRS = [(i, j) for i in range(1, 5) for j in range(i + 1, 5)]


def opened(u):
    """How much each of the six angles of methane opens in the pattern u, in parts of the largest one."""
    e = np.array(METHANE, float)
    out = []
    for s in (1e-4, -1e-4):
        d = (e + s * u)[1:] - (e + s * u)[0]
        d /= np.linalg.norm(d, axis=1)[:, None]
        out.append(np.array([np.arccos(d[i - 1] @ d[j - 1]) for i, j in PAIRS]))
    return (out[0] - out[1]) / 2e-4


@figure("f7-08-six-angles-five-bends", size=(FULL, 2.5), kind="drawing",
        alt="Left, methane with the numbers 1 to 4 at its hydrogen atoms. Right, six bars for the angles 1-2 to 3-4 in one bending pattern. The two angles 1-2 and 3-4 close by two degrees, and the other four open by one degree. The last bar has a red frame, because the other five fix it, and the sum of all six is zero.")
def six(c):
    page(c, FULL, 2.5)
    for k in range(len(MODES["methane"])):
        if MODES["methane"][k].row in ("E", "T2"):
            assert abs(opened(MODES["methane"][k].arrows).sum()) < 1e-3
    # one direction of the row E: the turn of the two pairs against each other
    e = np.array([-2, 1, 1, 1, 1, -2], float)
    u = np.array([MODES["methane"][k].arrows.ravel() for k in range(9) if MODES["methane"][k].row == "E"])
    m = np.array([opened(q.reshape(-1, 3)) for q in u])
    share = np.linalg.lstsq(m.T, e, rcond=None)[0]
    assert np.allclose(m.T @ share, e, atol=1e-3)
    pattern = (share @ u).reshape(-1, 3)
    pattern /= np.linalg.norm(pattern, axis=1).max()
    ball_and_stick(c, (25, 18, 1.55, (3.0, 3.1)), "CHHHH", METHANE, [(0, i) for i in (1, 2, 3, 4)], pattern, 0.75, size=1.15, names=("", "1", "2", "3", "4"))
    zero = 10.0
    for k, ((i, j), v) in enumerate(zip(PAIRS, e, strict=True)):
        y = 5.45 - 0.75 * k
        c.label((6.9, y), rf"\theta_{{{i}{j}}}", pos="center")
        square(c, (min(zero, zero + 0.8 * v), y - 0.2), (max(zero, zero + 0.8 * v), y + 0.2), color=STRETCH, fill=STRETCH if v > 0 else BEND, width=0.9)
        c.label((12.6, y), f"{v:+.0f}^\\circ", pos="center", color=WRONG if k == 5 else "ink")
    square(c, (6.4, 1.4), (13.15, 2.0), color=WRONG, width=1.3, dash="dashed")
    c.segment((zero, 1.35), (zero, 5.8), color="muted", width=0.8)
    c.segment((11.9, 1.2), (13.2, 1.2), width=0.9)
    c.label((12.6, 0.75), r"0^\circ", pos="center")
    c.text((11.0, 0.75), "sum", size="small")

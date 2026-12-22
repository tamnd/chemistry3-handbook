"""F4, Chapter 7, fig:arr-coin-sheet. Ammonia and water as a sheet for 16 coins, one circle for each electron."""

import numpy as np
from _f4_arrows import INK
from _f4_tags import STRUT, page

from chb.figlib import FULL, figure, tint

H = 2.6
AT = {"N": (3.2, 3.2), "Ha": (1.2, 3.2), "Hb": (3.2, 5.1), "Hc": (3.2, 1.3), "H": (7.7, 3.2), "O": (9.7, 3.2), "Hd": (9.7, 1.3)}
BONDS = [("N", "Ha"), ("N", "Hb"), ("N", "Hc"), ("O", "H"), ("O", "Hd")]
LONE = [("N", 0), ("O", 0), ("O", 90)]
R = 0.2
assert 2 * (len(BONDS) + len(LONE)) == 16


@figure("f4-07-coin-sheet", size=(FULL, H), aspect="auto", kind="drawing",
        alt="The letters of ammonia on the left and of water on the right, with a gap between them. Between two letters that are joined "
            "lie two circles. Beside nitrogen lies one more pair, on the side of the water. Beside oxygen lie two more pairs. There are "
            "8 circles for each molecule.")
def coin_sheet(c):
    page(c, FULL, H)

    def pair(m, along):
        n = np.array([-along[1], along[0]])
        for s in (1, -1):
            c.circle(tuple(np.asarray(m) + 1.12 * R * s * n), R, color=INK, width=0.8, fill=tint(INK, 0.8))

    for a, b in BONDS:
        p, q = np.array(AT[a]), np.array(AT[b])
        u = (q - p) / np.linalg.norm(q - p)
        pair((p + q) / 2, u)
    for a, angle in LONE:
        u = np.array([np.cos(np.radians(angle)), np.sin(np.radians(angle))])
        pair(np.array(AT[a]) + 0.62 * u, u)
    for a, p in AT.items():
        c.label(p, r"\mathbf{%s}" % a[0], pos="center")
    c.text((3.2, 6.2), STRUT + "ammonia, 8 coins", pos="center", color="muted")
    c.text((9.7, 6.2), STRUT + "water, 8 coins", pos="center", color="muted")

"""B1, Chapter 10, fig:swe-bands. Two bands of cellulose with their hydrogen bonds. The places are computed (UNITS and SHEET), and each dotted line joins two oxygen atoms at 2.7 to 2.9 Å."""

import numpy as np
from _b1 import page
from _b1_10 import BETA, GREY, SHEET, chain_in_space, polar, ruler, say, sticks, view
from chb.figlib import FULL, figure

H, S, N = 3.0, 0.42, 5
SELF, NEXT = "#0E7490", "#A21CAF"


def bonds(band, move):
    """The pairs of oxygen atoms with a hydrogen bond: inside the band, and from it to the next one."""
    at = {(k, a): p for k, a, p in band}
    inside = [(at[k, "O3"], at[k - 1, "O5"]) for k in range(1, N)] + [(at[k, "O6"], at[k - 1, "O2"]) for k in range(1, N)]
    across = [(at[k, "O6"], at[m, "O3"] + s * move) for k in range(N) for m in range(N) for s in (1, -1) if np.linalg.norm(at[k, "O6"] - at[m, "O3"] - s * move) < 3.0]
    assert all(2.7 < np.linalg.norm(p - q) < 2.95 for p, q in inside + across) and across
    return inside, across


@figure("b1-10-bands-side-by-side", size=(FULL, H), kind="molecule-3d",
        alt="Two straight chains of five glucose rings each, one above the other, as sticks with red oxygen atoms. In each chain every second ring is turned over. Dotted blue-green lines join neighbouring rings inside each chain on both sides of the link. Dotted red violet lines join the CH2OH group of one chain and an OH group of the other one.")
def f(c):
    page(c, FULL, H)
    band = chain_in_space("beta", N)
    move = SHEET[1] * np.array([*polar(SHEET[0]), 0])
    two = [[(k, a, p + s * move) for k, a, p in band] for s in (-0.5, 0.5)]
    at = view(S, (6.73, 4.35), SHEET[0])
    inside, across = bonds(band, move)
    for s in (-0.5, 0.5):
        for p, q in inside:
            c.segment(at(p + s * move)[:2], at(q + s * move)[:2], color=SELF, width=1.4, dash="dotted")
    seen = set()
    for p, q in across:
        up = float((q - p) @ move) > 0
        a, b = (p - move / 2, q - move / 2) if up else (p + move / 2, q + move / 2)
        c.segment(at(a)[:2], at(b)[:2], color=NEXT, width=1.4, dash="dotted")
        seen.add(up)
    for chain in two:
        sticks(c, chain, at, r=0.1, width=1.6, link=BETA)
    say(c, 0.3, 0.4, "dotted: hydrogen bonds", GREY, "right")
    say(c, 4.75, 0.4, "inside a band", SELF, "right")
    say(c, 7.55, 0.4, "from band to band", NEXT, "right")
    ruler(c, 11.0, 0.35, S, 5, "5 Å")

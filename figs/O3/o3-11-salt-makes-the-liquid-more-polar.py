"""O3, Chapter 11, fig:ipr-salt-more-polar. The ions of a salt stand near the two ends of a pass."""

from _o3_11 import GREY, STRUT, ion, page, spread, stretched, tint
from chb.figlib import FULL, figure


@figure("o3-11-salt-makes-the-liquid-more-polar", size=(FULL, 2.15), kind="drawing",
        alt="In the middle a stretched bond with a small plus on R and a small minus on Cl. Around the plus end stand anions Z, around the minus end cations M. Small discs of solvent fill the space between.")
def views(c):
    page(c, FULL, 2.15)
    x, y = 6.73, 2.65
    stretched(c, x, y, 1.15, 0.48)
    near = ((x - 2.75, y + 0.75, -1), (x - 2.35, y - 1.15, -1), (x - 0.55, y + 1.75, -1), (x + 2.75, y + 0.65, 1), (x + 2.35, y - 1.2, 1), (x + 0.75, y - 1.55, 1), (x - 4.9, y + 1.2, 1), (x + 4.95, y - 0.9, -1), (x - 4.8, y - 1.3, -1), (x + 4.8, y + 1.35, 1))
    for a, b, s in near:
        ion(c, a, b, "M^{+}" if s > 0 else "Z^{-}", s, 0.36)
    blocked = [(a, b) for a, b, _ in near] + [(x + d, y + e) for d in (-1.4, -0.9, -0.3, 0.3, 0.9, 1.4) for e in (-0.35, 0.1, 0.55)]
    for a, b in spread(40, (0.4, 0.75, 13.05, 4.6), 0.58, 8, blocked):
        c.circle((a, b), 0.12, fill=tint(GREY, 0.86), color=tint(GREY, 0.5), width=0.5)
    c.text((x, 0.3), STRUT + r"Z$^-$ stands more often near $\delta+$, and M$^+$ near $\delta-$", color="mutedtext")

"""P4, Chapter 7, fig:hit-bars. What the energy and what the steric factor cost, in powers of ten, for seven pairs."""

from _p4_07 import FULL, INK, PAIRS, READY, SHAPE, label, page, tint

from chb.figlib import figure

H = 3.1
assert [(round(p.lost[0], 1), round(p.lost[1], 1)) for p in PAIRS] == [(2.8, 1.7), (2.7, 2.5), (2.8, 2.1), (1.1, 2.2), (1.2, 2.4), (1.7, 2.4), (3.4, 3.3)]


@figure("p4-07-steric-factor-bars", size=(FULL, H), kind="graph",
        alt="Seven pairs of bars in powers of ten. The first part is the loss by the energy, the second the loss by the steric factor. For O with ozone 2.8 "
            "and 1.7, O with hydrogen peroxide 2.7 and 2.5, HO with hydrogen 2.8 and 2.1, HO with ammonia 1.1 and 2.2, HO with ozone 1.2 and 2.4, NO with "
            "ozone 1.7 and 2.4, NO2 with ozone 3.4 and 3.3.")
def steric_factor_bars(c):
    page(c, FULL, H)
    x0, k, top, h = 2.7, 1.45, 6.15, 0.68
    for i in range(8):
        c.segment((x0 + k * i, 1.15), (x0 + k * i, 6.6), color="muted", width=0.4, dash="dotted" if i else "solid")
        label(c, x0 + k * i, 1.05, "1" if not i else f"$10^{{-{i}}}$", "ink", "below", 3)
    for i, p in enumerate(PAIRS):
        y, x1, x2 = top - h * i, x0 + k * p.lost[0], x0 + k * (p.lost[0] + p.lost[1])
        label(c, x0 - 0.2, y, f"${p.tex}$", INK, "left", size="")
        for a, b, col, v in ((x0, x1, READY, p.lost[0]), (x1, x2, SHAPE, p.lost[1])):
            c.polygon([(a, y - 0.22), (b, y - 0.22), (b, y + 0.22), (a, y + 0.22)], color=col, width=0.8, fill=tint(col, 0.6))
            label(c, (a + b) / 2, y, f"{v:.1f}", col, "center")
    label(c, x0 + 1.5, 6.85, "energy", READY, "center")
    label(c, x0 + 6.0, 6.85, "steric factor", SHAPE, "center")
    label(c, 7.7, 0.25, "share of all meetings that is left", "muted", "center")

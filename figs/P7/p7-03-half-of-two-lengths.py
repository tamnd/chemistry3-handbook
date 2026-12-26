"""P7, Chapter 3, fig:com-half-of-two-lengths. The reach of a charge and the Debye length, to scale, for three solutions."""

from _p7 import ANION, CATION, STRUT, page, tint
from _p7_03 import REACH, gamma, thick

from chb.figlib import FULL, figure

ROWS = [(m, thick(m), REACH / thick(m) / 2, gamma(m)) for m in (0.001, 0.01, 0.1)]
assert [(round(h, 3), round(g, 3)) for _, _, h, g in ROWS] == [(0.037, 0.964), (0.117, 0.889), (0.371, 0.690)]


@figure("p7-03-half-of-two-lengths", size=(FULL, 2.4), kind="drawing",
        alt="Three pairs of bars on one scale. The upper bar is always 0.715 nm. The lower one is 9.63 nm at 0.001, 3.04 nm at 0.01 and 0.96 nm at 0.1 "
            "mol/kg. Half of the ratio is 0.037, 0.117 and 0.371, and gamma is 0.964, 0.889 and 0.690.")
def bars(c):
    page(c, FULL, 2.4)
    k, x0 = 0.7, 2.6
    c.text((11.0, 5.65), STRUT + "half the ratio")
    c.label((12.85, 5.65), r"\gamma", pos="center")
    for n, (m, lam, half, g) in enumerate(ROWS):
        y = 4.75 - 1.8 * n
        for h, w, ink in ((0.42, REACH, CATION), (0.0, lam, ANION)):
            c.path([(x0, y + h - 0.17), (x0 + k * w, y + h - 0.17), (x0 + k * w, y + h + 0.17), (x0, y + h + 0.17)], closed=True, color=ink,
                   width=0.8, fill=tint(ink, 0.55 if ink == CATION else 0.8))
        c.text((0.2, y + 0.2), STRUT + f"{m:g} mol/kg", pos="right", gap=0)
        c.label((x0 + k * REACH, y + 0.42), r"r_\mathrm{c} = 0.715\ \mathrm{nm}", pos="right", gap=3)
        c.label((x0 + k * lam, y - 0.02) if lam < 8 else (x0 + k * lam / 2, y - 0.19), rf"\lambda_\mathrm{{D}} = {lam:.2f}\ \mathrm{{nm}}",
                pos="right" if lam < 8 else "below", gap=3 if lam < 8 else 1)
        c.text((11.0, y + 0.2), f"{half:.3f}")
        c.text((12.85, y + 0.2), f"{g:.3f}")

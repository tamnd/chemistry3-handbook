"""A1, Chapter 3, fig:std-shares. The four shares of the square of the uncertainty of one run."""

from _a1_03 import BASE, STRUT, page, tint

from chb.figlib import FULL, figure

PARTS = (("the burette", 100 * 0.05 / 3 ** 0.5 / 24.87), ("the end point", 100 * 0.02 / 24.87), ("the mass", 100 * 0.15 / 510.5), ("the purity", 0.0076 / 2.04))
SUM = sum(u * u for _, u in PARTS)
SHARE = [100 * u * u / SUM for _, u in PARTS]
assert [round(s, 1) for s in SHARE] == [64.7, 31.1, 4.1, 0.1] and round(SUM ** 0.5, 3) == 0.144


@figure("a1-03-which-bar-wins", size=(FULL, 1.75), aspect="auto", kind="graph",
        alt="Four bars of the shares in the square of the uncertainty: the burette 65 percent, the end point 31 percent, the mass 4 percent and the purity 0.1 percent.")
def shares(c):
    page(c, FULL, 1.75)
    x0, k = 2.75, 8.9 / 65
    for j, ((name, u), s) in enumerate(zip(PARTS, SHARE, strict=True)):
        y = 3.55 - 0.95 * j
        c.text((x0 - 0.2, y), STRUT + name, pos="left")
        c.polygon([(x0, y - 0.3), (x0 + k * s, y - 0.3), (x0 + k * s, y + 0.3), (x0, y + 0.3)], fill=tint(BASE, 0.45 if j == 0 else 0.75), color=BASE, width=1.0)
        words = f"{s:.0f} \\%" if s > 1 else "0.1 \\%"
        c.text((x0 + k * s + 0.12, y), STRUT + words, pos="right")
        if j < 2:
            c.text((x0 + 0.2, y), STRUT + f"{u:.3f} \\% of the volume", pos="right")
    c.segment((x0, 0.25), (x0, 4.0), color="ink", width=1.0)

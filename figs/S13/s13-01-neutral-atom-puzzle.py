"""S13, Chapter 1, fig:ray-puzzle. The charge and the mass of a neutral atom of carbon, shared between its electrons and the rest."""

from _s13_01 import ELECTRON, PROTON, WIDE, electron, figure, page, tint

SHARE = 6 * 0.000548579909 / 12
assert f"{100 * SHARE:.3f}" == "0.027"


@figure("s13-01-neutral-atom-puzzle", size=(WIDE, 1.75), kind="graph",
        alt="Two bars. Charge: a blue half with six electrons, minus 6, and a red half of the same length, the rest, plus 6. Mass: a bar "
            "that is all red, the rest, 99.97 percent, with a blue line at its left end, the electrons, 0.03 percent.")
def puzzle(c):
    page(c, WIDE, 1.75)
    x0, long = 1.7, 8.6
    for y, name in ((2.9, "charge"), (0.95, "mass")):
        c.text((x0 - 0.2, y + 0.45), name, pos="left", gap=0)
    half = x0 + long / 2
    c.path([(x0, 2.9), (half, 2.9), (half, 3.8), (x0, 3.8)], closed=True, color=ELECTRON, width=0.9, fill=tint(ELECTRON, 0.85))
    c.path([(half, 2.9), (x0 + long, 2.9), (x0 + long, 3.8), (half, 3.8)], closed=True, color=PROTON, width=0.9, fill=tint(PROTON, 0.85))
    for i in range(6):
        electron(c, x0 + long / 12 * (i + 0.5), 3.35, 0.19)
    c.text((half + long / 4, 3.35), "the rest: +6", pos="center")
    c.text((x0 + long / 4, 3.85), "electrons: −6", pos="above", gap=2, color=ELECTRON)
    c.path([(x0, 0.95), (x0 + long, 0.95), (x0 + long, 1.85), (x0, 1.85)], closed=True, color=PROTON, width=0.9, fill=tint(PROTON, 0.85))
    c.segment((x0, 0.95), (x0, 1.85), color=ELECTRON, width=1.0)
    c.text((x0 + long / 2, 1.4), "the rest: 99.97 percent", pos="center")
    c.text((x0 - 0.05, 0.85), "electrons: 0.03 percent", pos="below right", gap=1, color=ELECTRON)

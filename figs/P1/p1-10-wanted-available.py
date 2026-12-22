"""P1, Chapter 10, fig:lew-wanted-available. The places and the electrons of three molecules as bars."""

from _p1_10 import CO2, MARK, N2, WATER, ROOM, draw

from chb.figlib import FULL, figure
from chb.figlib import tint

U, H = 0.26, 0.34


@figure("p1-10-wanted-available", size=(FULL, 2.75), kind="drawing",
        alt="Three pairs of bars made of squares. Water: 12 places, 8 electrons, 4 missing, so 2 shared pairs. Nitrogen: 16 "
            "places, 10 electrons, 6 missing, 3 shared pairs. Carbon dioxide: 24 places, 16 electrons, 8 missing, 4 "
            "shared pairs. Beside each stands the drawing.")
def wanted(c):
    c.fixed = 1.0
    for y, d, at, name in ((4.2, WATER, (11.4, 4.75), "water"), (2.1, N2, (10.95, 2.44), "nitrogen"), (0, CO2, (10.45, 0.34), "carbon dioxide")):
        w, a = sum(ROOM.get(x[0], 8) for x in d.atoms), d.electrons
        b = (w - a) // 2
        assert b == sum(d.bonds.values()) and d.full
        c.text((0, y + 2 * H + 0.24), name, pos="right", gap=0, color=MARK)
        for row, n, words in ((1, w, f"{w} places"), (0, a, f"{a} electrons")):
            for k in range(n):
                x = 2.2 + k * U
                c.polygon([(x, y + row * H), (x + U, y + row * H), (x + U, y + row * H + 0.9 * H), (x, y + row * H + 0.9 * H)], width=0.6,
                          fill="white" if row else tint(MARK, 0.55))
            c.text((2.05, y + row * H + 0.45 * H), words, pos="left", gap=0)
        c.brace((2.2 + w * U, y - 0.02), (2.2 + a * U, y - 0.02), f"{w - a} short: {b} shared pairs", math=False)
        draw(c, d, at)

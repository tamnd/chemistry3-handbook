"""S14, Chapter 2, fig:giv-pair-row-floor-block. The energy for each plus with one minus: a pair, a row, a floor, a block."""

from _s14_02 import EDGE, MARK, STRUT, View, block, floor, ion, page, tint

from chb.figlib import FULL, figure

# The sums over all ions, without an end, in units of the energy of one pair: Madelung numbers of a row, a square floor
# and the block of table salt.
SUMS = (1.0, 1.38629, 1.61554, 1.74756)
WORDS = ("a pair", "a row", "a floor", "a block")
PAIR = 1439.96 / EDGE
VALUES = [round(PAIR * s, 2) for s in SUMS]
assert VALUES == [5.11, 7.08, 8.25, 8.92]


@figure("s14-02-pair-row-floor-block", size=(FULL, 2.8), kind="graph",
        alt="Four pictures over four bars that hang down from the line of zero. A pair: minus 5.11 eV. A row: minus 7.08 eV. A floor: minus 8.25 eV. A block: minus 8.92 eV.")
def pair_row_floor_block(c):
    page(c, FULL, 2.8)
    zero, k = 4.0, 0.36
    c.segment((0.9, zero), (13.2, zero), color="ink", width=1.4)
    c.label((0.8, zero), "0", pos="left")
    for i, (v, words) in enumerate(zip(VALUES, WORDS, strict=True)):
        x = 2.35 + 3.1 * i
        c.polygon([(x - 0.62, zero), (x + 0.62, zero), (x + 0.62, zero - k * v), (x - 0.62, zero - k * v)], fill=tint(MARK, 0.72), color=MARK, width=1.0)
        c.label((x, zero - k * v - 0.32), rf"-{v:.2f}\,\mathrm{{eV}}", pos="center")
        c.text((x, 6.85), STRUT + words, color=MARK)
    ion(c, 2.0, 5.4, True, 0.21)
    ion(c, 2.7, 5.4, False, 0.31)
    for j in range(4):
        ion(c, 4.55 + 0.6 * j, 5.4, j % 2 == 0, 0.2 if j % 2 == 0 else 0.29)
    for u in (4.05, 4.18, 6.82, 6.95):
        c.circle((u, 5.4), 0.025, color="muted", fill="muted", width=0.3)
    floor(c, 7.65, 6.2, 4, 4, 0.55, r=(0.35, 0.52))
    block(c, View(11.65, 5.4, 0.42, az=30, el=22), 4, r=(0.36, 0.56))


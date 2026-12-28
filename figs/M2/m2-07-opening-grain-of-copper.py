"""M2, Chapter 7, fig:rtb-opening. A grain of copper with 1e20 atoms, a row of its atoms, and a ladder with too many rungs."""

from _m2_bands import (
    BACK,
    COPPER,
    FULL,
    FULLC,
    MAIN,
    atoms,
    figure,
    limits,
    math,
    np,
    page,
    say,
    tint,
)

EDGE, PER_CELL, ATOMS = 361.5e-12, 4, 1e20                  # the cell of copper (swanson1953a) with its four atoms
GRAIN = (ATOMS / PER_CELL * EDGE**3) ** (1 / 3)
NEAR = EDGE / math.sqrt(2)
assert round(1e3 * GRAIN, 2) == 1.06 and round(1e12 * NEAR, 1) == 255.6 and round(GRAIN / NEAR / 1e6, 1) == 4.1


@figure("m2-07-opening-grain-of-copper", size=(FULL, 2.4), kind="drawing",
        alt="Three pictures with lines of a lens between them. Left: a grain of copper with an edge of about one millimetre, on a finger. Middle: a row of five "
            "atoms of copper, 256 pm from one to the next. Right: a ladder of levels between two dashed lines, and the rungs stand so close that they run together.")
def opening(c):
    page(c, FULL, 2.4)
    x, y = 2.0, 2.75
    pts = [(-0.75, -0.55), (0.1, -0.85), (0.8, -0.4), (0.7, 0.45), (-0.05, 0.8), (-0.8, 0.35)]
    c.polygon([(x + a, y + b) for a, b in pts], color=COPPER, width=1.2, fill=tint(COPPER, 0.5))
    for a, b in (((-0.75, -0.55), (0.05, -0.05)), ((0.8, -0.4), (0.05, -0.05)), ((-0.05, 0.8), (0.05, -0.05))):
        c.segment((x + a[0], y + a[1]), (x + b[0], y + b[1]), color=COPPER, width=0.7)
    c.path([(x - 0.8, y - 1.15), (x + 0.8, y - 1.15)], color="ink", width=0.8, arrow="<->")
    say(c, x, y - 1.45, "about 1 mm")
    say(c, x, 5.05, "a grain with", "$10^{20}$ atoms")
    x0, y = 5.0, 2.75
    row = atoms(c, x0, y, 5, step=0.8, r=0.36)
    c.path([(row[1], y - 0.62), (row[2], y - 0.62)], color="ink", width=0.8, arrow="<->")
    say(c, (row[1] + row[2]) / 2, y - 0.95, "256 pm")
    say(c, row[2], 5.05, "a row of its atoms,", "four million from edge to edge")
    for q in ((x0 - 0.45, y + 0.45), (x0 - 0.45, y - 0.45)):
        c.segment((2.55, 2.8 + (0.05 if q[1] > y else -0.05)), q, color="muted", width=0.7, dash="dashed", layer=BACK)
    x, y, s = 11.6, 2.5, 0.8
    limits(c, x - 0.75, x + 0.75, y, s, middle=False, names=None)
    for t in np.linspace(0, math.pi, 61):
        v = -2 * math.cos(t)
        c.segment((x - 0.55, y + s * v), (x + 0.55, y + s * v), color=FULLC if v < 0 else "#6B7280", width=0.5, layer=MAIN)
    say(c, x, 5.05, "and a ladder with", "a rung for each atom?")
    c.path([(9.05, 2.75), (10.45, 2.75)], color="ink", width=1.0, arrow="->")

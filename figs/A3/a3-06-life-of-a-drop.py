"""A3, Chapter 6, fig:flm-life. The life of a drop in a flame in five steps: fog, dry grain, gas, atoms, ions."""

from _a3 import ANALYTE, BLANK, page, tint
from _a3_06 import GLASS, GLOW, HOT, atom, electron, ion, words

from chb.figlib import FULL, figure

H = 2.35
NAMES = ("1  fog", "2  dry grain", "3  gas", "4  atoms", "5  ions")


@figure("a3-06-life-of-a-drop", size=(FULL, H), kind="particles",
        alt="Five round fields in a row, joined by arrows. A drop of water with ions of sodium and chlorine in it, a small dry grain of the same ions, pairs of sodium and chlorine, "
            "free atoms, and at last ions of sodium with free electrons. A frame marks the fourth field: here the instrument looks.")
def life(c):
    page(c, FULL, H)
    c.polygon([(0.1, 0.95), (13.3, 0.95), (13.3, 4.75), (0.1, 4.75)], fill=tint(HOT, 0.75), color=None)
    r, xs = 1.05, [1.45 + 2.64 * k for k in range(5)]
    for k, x in enumerate(xs):
        c.circle((x, 3.05), r, fill=tint(GLASS, 0.3) if k == 0 else "white", color=ANALYTE if k == 3 else GLOW, width=2.0 if k == 3 else 0.8)
        words(c, x, 1.55, NAMES[k])
        if k:
            c.arrow((x - 1.55, 3.05), (x - 1.1, 3.05), color=GLOW, width=1.3)
    for dx, dy in ((-0.5, 0.35), (0.35, 0.55), (0.1, -0.5)):
        ion(c, xs[0] + dx, 3.05 + dy, 0.15)
    for dx, dy in ((-0.45, -0.3), (0.55, -0.1), (-0.05, 0.15)):
        atom(c, xs[0] + dx, 3.05 + dy, 0.19, BLANK, open_=True)
    for i in range(3):
        for j in range(2):
            x, y = xs[1] - 0.3 + 0.3 * i, 2.9 + 0.3 * j
            if (i + j) % 2:
                atom(c, x, y, 0.16, BLANK, open_=True)
            else:
                ion(c, x, y, 0.13)
    for dx, dy in ((-0.45, 0.4), (0.3, 0.05), (-0.35, -0.5)):
        atom(c, xs[2] + dx, 3.05 + dy, 0.14)
        atom(c, xs[2] + dx + 0.3, 3.05 + dy + 0.08, 0.17, BLANK, open_=True)
    for dx, dy in ((-0.55, 0.3), (0.25, 0.6), (-0.3, -0.45)):
        atom(c, xs[3] + dx, 3.05 + dy, 0.14)
    for dx, dy in ((0.6, 0.15), (-0.15, 0.1), (0.55, -0.6)):
        atom(c, xs[3] + dx, 3.05 + dy, 0.17, BLANK, open_=True)
    for dx, dy in ((-0.5, 0.4), (0.4, 0.45), (0.05, -0.5)):
        ion(c, xs[4] + dx, 3.05 + dy, 0.15)
    for dx, dy in ((0.0, 0.1), (0.62, -0.05), (-0.5, -0.35)):
        atom(c, xs[4] + dx, 3.05 + dy, 0.17, BLANK, open_=True)
    for dx, dy in ((-0.1, 0.75), (0.5, -0.5), (-0.75, 0.0)):
        electron(c, xs[4] + dx, 3.05 + dy)
    words(c, xs[3], 4.4, "the instrument looks here", color=ANALYTE)
    c.arrow((0.3, 0.55), (4.1, 0.55), color=GLOW, width=1.3)
    words(c, 4.3, 0.55, "higher up in the flame, and hotter", pos="right", color="mutedtext")
    atom(c, 9.6, 0.55, 0.13)
    words(c, 9.85, 0.55, "Na", pos="right")
    ion(c, 10.8, 0.55, 0.13)
    words(c, 11.05, 0.55, "Na$^+$", pos="right")
    atom(c, 12.2, 0.55, 0.15, BLANK, open_=True)
    words(c, 12.48, 0.55, "Cl", pos="right")

"""E1, Chapter 3, fig:tee-swap. The pipe with hydroxide ions and the pipe with fluoride ions, from the measured heights."""

from _e1 import page, tint
from _e1_03 import CALCIUM, CELLS, FLUORIDE, HYDROXIDE, STRUT

from chb.figlib import FULL, figure

S = 0.36                                                    # cm for one angstrom
C = CELLS["OH"][1]
OFF = (0.25 - CELLS["OH"][2]["X"][2]) * C
assert round(OFF, 2) == 0.36 and CELLS["F"][2]["X"][2] == 0.25


@figure("e1-03-fluoride-in-the-crystal", size=(FULL, 2.75), kind="crystal",
        alt="Two pipes with four flat triangles of calcium ions, seen from the side. Left, a hydroxide ion stands somewhat under each triangle. Right, a fluoride ion lies in the "
            "middle of each triangle.")
def swap(c):
    page(c, FULL, 2.75)
    for x, words, below in ((2.4, "with hydroxide", "0.036 nm beside the triangle"), (8.9, "with fluoride", "in the middle of the triangle")):
        c.text((x, 6.6), STRUT + words)
        c.text((x, 0.3), STRUT + below)
        for y0, y1 in ((0.75, 6.2),):
            for s in (-1, 1):
                c.path([(x + s * 1.35, y0), (x + s * 1.35, y1)], color="muted", width=0.7, dash="dashed")
        for k in range(4):
            y = 1.45 + k * S * C / 2
            c.path([(x - 0.85, y), (x + 0.85, y)], color=CALCIUM, width=0.9)
            for u in (-0.85, 0.42, 0.85) if k % 2 else (-0.85, -0.42, 0.85):
                c.circle((x + u, y), 0.17, color=CALCIUM, fill=tint(CALCIUM, 0.55), width=0.8)
            if x < 5:
                c.circle((x, y - S * OFF), 0.3, color=HYDROXIDE, fill=tint(HYDROXIDE, 0.6), width=0.9)
                c.circle((x, y - S * OFF - S * 0.97), 0.13, color=HYDROXIDE, fill="white", width=0.8)
            else:
                c.circle((x, y), 0.28, color=FLUORIDE, fill=tint(FLUORIDE, 0.5), width=0.9)
    y = 1.45 + 3 * S * C / 2
    for a, b, words in (((3.3, y), (4.1, y + 0.55), "calcium"), ((2.7, y - S * OFF), (4.1, y - 0.35), "oxygen of $\\mathrm{OH^-}$"), ((2.53, y - S * OFF - 0.35), (4.1, y - 1.25), "hydrogen")):
        c.segment(a, b, color="muted", width=0.6)
        c.text((b[0] + 0.05, b[1]), STRUT + words, pos="right", gap=0, halo=True)
    c.segment((9.18, y), (10.75, y + 0.45), color="muted", width=0.6)
    c.label((10.8, y + 0.45), r"\mathrm{F^-}", pos="right", gap=1)

"""I2, Chapter 3, fig:cis-clay. The lab in four steps."""

import math

from _i2_03 import ACROSS, INK, LEFT, SMALL, bow, clay, hand, number, page, panel, tint

from chb.figlib import FULL, figure

WOOD, CLAY = "#A16207", "#D97706"
BLADES = ((0, 5), (2, 1), (3, 4))


def model(c, x, y, s, blades):
    """The metal ball, six arms of 7 with a mark at 5, and some blades."""
    at = [(x + s * u, y + s * v) for u, v in SMALL]
    mark = [(x + 5 / 7 * s * u, y + 5 / 7 * s * v) for u, v in SMALL]
    for k in (4, 5, 1):
        c.segment((x, y), at[k], color=tint(WOOD, 0.35), width=2.2)
    c.circle((x, y), 0.215 * s, fill="#CBD5E1", color="#475569", width=1.2)
    for k in (0, 2, 3):
        c.segment((x + 0.13 * s * SMALL[k][0], y + 0.13 * s * SMALL[k][1]), at[k], color=WOOD, width=2.6)
    for p, q in blades:
        bow(c, mark[p], mark[q], (x, y), out=0.2, colour=LEFT, width=2.6)
    for k in range(6):
        c.circle(at[k], 0.17, fill=tint(CLAY, 0.4), color=CLAY, width=1.0)
        c.circle(mark[k], 0.055, fill=INK, color=None)
    return at, mark


@figure("i2-03-clay-and-cord", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="Four panels. One: a toothpick with a small ball at one end and a pen mark 4.5 centimetres from the other end. Two: a large ball with six arms at "
            "right angles, and the marks are 5 centimetres from the middle. Three: one wire goes as a bow from a mark to the mark of a neighbour. Four: "
            "the model along a face with three wires, all against the clock.")
def clay_and_cord(c):
    page(c, FULL, 3.3)
    assert hand(BLADES) == "Λ" and all(ACROSS[p] != q for p, q in BLADES) and abs(math.hypot(5, 5) - 7.1) < 0.05
    for k, (x0, y0) in enumerate(((0.13, 4.25), (6.79, 4.25), (0.13, 0.1), (6.79, 0.1))):
        panel(c, x0, y0, x0 + 6.54, y0 + 4.03)
        number(c, (x0 + 0.38, y0 + 3.65), k + 1)
    y, x0, cm = 6.3, 0.95, 0.72
    c.segment((x0, y), (x0 + 6.5 * cm, y), color=WOOD, width=3.0)
    c.circle((x0 + 6.5 * cm, y), 0.24, fill=tint(CLAY, 0.4), color=CLAY, width=1.1)
    c.segment((x0 + 4.5 * cm, y - 0.16), (x0 + 4.5 * cm, y + 0.16), color=INK, width=2.2)
    c.arrow((x0, y - 0.55), (x0 + 4.5 * cm, y - 0.55), color="mutedtext", width=1.0, both=True)
    c.text((x0 + 2.25 * cm, y - 0.88), r"\strut 4.5", gap=0)
    c.text((x0 + 4.5 * cm, y + 0.5), r"\strut pen mark", gap=0, color="mutedtext")
    at, mark = model(c, 9.4, 6.25, 1.6, ())
    c.arrow((9.4 + 0.28, 6.25), (mark[0][0] + 0.28, mark[0][1]), color="mutedtext", width=1.0, both=True)
    c.text((9.85, 6.95), r"\strut 5", pos="right", gap=0)
    c.text((11.2, 6.9), r"\strut six arms,", pos="right", gap=0, color="mutedtext")
    c.text((11.2, 6.4), r"\strut each at a", pos="right", gap=0, color="mutedtext")
    c.text((11.2, 5.9), r"\strut right angle", pos="right", gap=0, color="mutedtext")
    model(c, 2.7, 2.1, 1.6, BLADES[:1])
    c.text((4.55, 2.7), r"\strut wire of 9,", pos="right", gap=0, color="mutedtext")
    c.text((4.55, 2.2), r"\strut mark to mark,", pos="right", gap=0, color="mutedtext")
    c.text((4.55, 1.7), r"\strut a small bow", pos="right", gap=0, color="mutedtext")
    clay(c, (9.3, 2.0), 1.55, 60)
    c.text((11.2, 2.7), r"\strut along a face:", pos="right", gap=0, color="mutedtext")
    c.text((11.2, 2.2), r"\strut three blades,", pos="right", gap=0, color="mutedtext")
    c.text((11.2, 1.7), r"\strut one hand", pos="right", gap=0, color="mutedtext")

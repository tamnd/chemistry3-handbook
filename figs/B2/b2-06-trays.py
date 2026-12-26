"""B2, Chapter 6: the opening, the three views, the trays that come round, and how long a stock of trays lasts."""

import math

from _b2_06 import (
    CO2,
    ELECTRON,
    FULL,
    GREY,
    HEAT,
    INK,
    NAD,
    NADH,
    RIGHT,
    SUGAR,
    WRONG,
    YEAST,
    Plot,
    card,
    cup,
    figure,
    near,
    oval,
    page,
    rect,
    sugar,
    tint,
    tray,
    words,
)


def ethanol(c, x, y, r=0.1):
    """A molecule of ethanol: two carbon atoms and an oxygen."""
    for dx, dy, ink in ((-1.5, 0, "#374151"), (0, 0.7, "#374151"), (1.5, 0, "#DC2626")):
        c.circle((x + dx * r, y + dy * r), r, fill=ink, color="white", width=0.4)


@figure("b2-06-opening-thrown-away", size=(FULL, 2.3), kind="drawing",
        alt="On the left a small burner with ethanol and a flame. On the right a yeast cell. Sugar goes in on its left side, and ethanol molecules leave on its right side. The cell keeps a round tray.")
def opening(c):
    page(c, FULL, 2.3)
    rect(c, 1.0, 0.95, 3.6, 2.1, tint("#93C5FD", 0.5), GREY, 1.2)
    rect(c, 2.0, 2.1, 2.6, 2.5, "#E5E7EB", GREY, 1.0)
    for s, ink in ((1.0, "#F59E0B"), (0.55, "#60A5FA")):
        c.polygon([(2.3 + 0.5 * s * math.sin(math.pi * t) * (1 if side else -1) * (1 - 0.35 * t), 2.5 + 2.1 * s * t) for side in (0, 1) for t in ([k / 20 for k in range(21)] if side == 0 else [k / 20 for k in range(20, -1, -1)])], fill=ink, color=None)
    for u, v in ((1.5, 1.5), (2.2, 1.3), (2.9, 1.6)):
        ethanol(c, u, v)
    words(c, 2.3, 0.5, "ethanol burns: good fuel")
    oval(c, 8.6, 3.0, 2.0, 1.5, YEAST)
    oval(c, 10.45, 4.35, 0.62, 0.55, YEAST)
    words(c, 8.6, 0.95, "a yeast cell", YEAST)
    for k in range(3):
        sugar(c, 5.0 + 0.55 * k, 3.35 - 0.5 * (k % 2), 0.22)
    c.arrow((6.15, 3.0), (7.2, 3.0), color=SUGAR, width=1.6)
    words(c, 5.2, 2.3, "sugar", SUGAR)
    tray(c, 8.6, 3.2, full=False, r=0.42, words="")
    words(c, 8.6, 2.45, "this it keeps", ELECTRON)
    c.arrow((10.0, 3.0), (11.2, 3.0), color=INK, width=1.6)
    for u, v in ((11.6, 3.3), (12.3, 2.8), (12.75, 3.45), (11.9, 2.3)):
        ethanol(c, u, v)
    words(c, 12.1, 1.75, "ethanol goes")


@figure("b2-06-three-views-foam", size=(FULL, 2.3), kind="three-views",
        alt="Three panels. What you see: a cup of water with a layer of foam. What is there: yeast cells between which bubbles of carbon dioxide and molecules of ethanol move. "
            "What one writes: one glucose gives two ethanol and two carbon dioxide.")
def views(c):
    page(c, FULL, 2.3)
    for k, said in enumerate(("what you see", "what is there", "what one writes")):
        x0 = 0.1 + 4.5 * k
        card(c, x0, 0.2, x0 + 4.25, 5.05)
        words(c, x0 + 2.12, 5.4, said)
    cup(c, 2.2, 0.8, 2.6, 3.7, 1.7, 1.3)
    card(c, 4.75, 0.4, 8.7, 4.85, color=None, fill="#FEFCE8")
    for u, v in ((5.7, 3.9), (7.7, 3.3), (6.2, 1.6)):
        oval(c, u, v, 0.72, 0.55, YEAST)
    for u, v, r in ((6.75, 4.2, 0.24), (6.9, 2.5, 0.32), (7.7, 1.9, 0.2)):
        c.circle((u, v), r, fill="white", color=GREY, width=0.9)
    words(c, 6.9, 2.5, CO2, size="tiny")
    for u, v in ((5.3, 2.8), (7.9, 4.35), (7.4, 1.2), (5.3, 1.0), (6.1, 2.75)):
        ethanol(c, u, v)
    for y, said, ink in ((4.1, r"$\mathrm{C_6H_{12}O_6}$", SUGAR), (2.5, r"$\mathrm{2\,C_2H_5OH}$", INK), (1.7, "+", INK), (0.95, r"$\mathrm{2\,CO_2}$", GREY)):
        words(c, 11.2, y, said, ink)
    c.arrow((11.2, 3.75), (11.2, 2.9), color=INK, width=1.4)


@figure("b2-06-trays-come-round", size=(FULL, 2.6), kind="drawing",
        alt="A box step 6 above and a box last step below. On the right two full trays, NADH, go down from step 6 to the last step. On the left two empty trays, NAD plus, go back up. "
            "Sugar comes to step 6 from the left, and two pyruvate go from it to the last step and become what leaves the cell.")
def rounds(c):
    page(c, FULL, 2.6)
    for y, said, ink in ((5.0, "step 6 of glycolysis", SUGAR), (1.4, "the last step", RIGHT)):
        c.rounded_rect(4.6, y - 0.45, 8.8, y + 0.45, 0.16, fill=tint(ink, 0.88), color=ink, width=1.4)
        words(c, 6.7, y, said, ink)
    sugar(c, 1.1, 5.0, 0.4)
    words(c, 1.1, 4.25, "one glucose", SUGAR)
    c.arrow((1.75, 5.0), (4.45, 5.0), color=SUGAR, width=1.6)
    c.path([(8.95, 5.0), (10.4, 4.7), (11.0, 3.2), (10.4, 1.7), (8.95, 1.4)], color=ELECTRON, width=1.8, smooth=True, arrow="->")
    c.path([(4.45, 1.4), (3.0, 1.7), (2.4, 3.2), (3.0, 4.25), (4.45, 4.75)], color=ELECTRON, width=1.8, smooth=True, arrow="->", dash="dashed")
    for s in (-0.42, 0.42):
        tray(c, 11.75, 3.2 + s, full=True, words="", r=0.32)
        tray(c, 1.55, 3.2 + s, full=False, words="", r=0.32)
    words(c, 11.75, 2.1, NADH, ELECTRON)
    words(c, 1.55, 2.1, NAD, ELECTRON)
    c.arrow((6.7, 4.4), (6.7, 2.0), color=INK, width=1.4)
    words(c, 6.9, 3.2, "2 pyruvate", pos="right")
    c.arrow((6.7, 0.9), (6.7, 0.25), color=INK, width=1.4)
    words(c, 6.9, 0.55, "what leaves the cell", pos="right")


STOCK, FLOW = 0.5, 1.0                   # mmol/kg of empty trays, mmol/(kg s) of glucose


def left(t, back):
    """Empty trays after t seconds if the share `back` of the loaded ones is emptied again."""
    return max(0.0, STOCK - 2 * FLOW * (1 - back) * t)


@figure("b2-06-trays-run-out", size=(FULL, 2.7), kind="graph",
        alt="Empty trays against the time from 0 to 3 seconds, from 0.5 millimoles for one kilogram. Without a way back the line falls to zero in 0.25 seconds. "
            "With half of the trays coming back it takes 0.5 seconds, with 90 percent 2.5 seconds. With all of them the line stays level.")
def run_out(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.3, 1.25, 12.0, 5.9), (0, 3), (0, 0.6))
    p.axes((0, 0.5, 1, 1.5, 2, 2.5, 3), (0, 0.1, 0.2, 0.3, 0.4, 0.5), "time, s", "empty trays, mmol/kg", grid=True)
    for back, ink, said, at in ((0.0, HEAT, "none", (0.015, 0.032)), (0.5, YEAST, "50 percent", (0.36, 0.2)),
                                      (0.9, ELECTRON, "90 percent", (1.35, 0.265)), (1.0, RIGHT, "all come back", (2.1, 0.535))):
        end = 3.0 if back == 1 else STOCK / (2 * FLOW * (1 - back))
        p.points([0, end], [STOCK, left(end, back)], ink, 1.8)
        p.text(*at, said, ink, "right")
        if back < 1:
            p.dots([end], [0], 2.2, ink)
    near(STOCK / (2 * FLOW), 0.25, 2)
    near(STOCK / (2 * FLOW * 0.1), 2.5, 2)
    words(c, 13.3, 6.25, "computed, invented muscle", GREY, "left")


@figure("b2-06-check-full-trays", size=(FULL, 2.7), kind="drawing",
        alt="Four cells with ten trays each. A: two full, eight empty, four loaded and four emptied in a second. B: eight full, two empty, four loaded and three emptied. "
            "C: all ten full, none loaded and none emptied. D: four full, six empty, four loaded and none emptied.")
def four_cells(c):
    page(c, FULL, 2.7)
    for k, (name, empty, load, off) in enumerate((("A", 8, 4, 4), ("B", 2, 4, 3), ("C", 0, 0, 0), ("D", 6, 4, 0))):
        x0 = 0.1 + 3.35 * k
        card(c, x0, 0.25, x0 + 3.2, 6.0)
        words(c, x0 + 0.4, 5.6, name)
        for i in range(10):
            tray(c, x0 + 0.45 + 0.575 * (i % 5), 4.6 - 0.75 * (i // 5), full=i >= empty, r=0.24, words="")
        words(c, x0 + 0.2, 2.75, "in a second:", GREY, "right")
        words(c, x0 + 0.2, 2.1, "loaded", pos="right")
        words(c, x0 + 2.9, 2.1, str(load), pos="left")
        words(c, x0 + 0.2, 1.5, "emptied", pos="right")
        words(c, x0 + 2.9, 1.5, str(off), pos="left")
        if name == "D":
            words(c, x0 + 1.6, 0.8, "no last enzyme", WRONG)
    near((2 / (4 - 3)), 2, 1)
    near(6 / 4, 1.5, 1)

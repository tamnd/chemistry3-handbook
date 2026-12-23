"""P4, Chapter 8, fig:pas-balance-with-the-top. The ladder of energies up to the pass: collisions fill it again, and a few leave at the top."""

from _p4_08 import FORWARD, FULL, GREY, INK, PASS, SMALL, USED, boxed, land, lines, math, np, page, text, tint

from chb.figlib import figure

H = 3.0
FLOOR, STEP = 1.0, 0.86
FILLED = (24, 12, 6, 3, 1)                             # on the five steps of the ladder: each step has half of the one below


def ground(x):
    """The left valley, the pass at x = 8.3 and the way down."""
    if x < 1.0:
        return FLOOR + 3.9 * (1 - x) ** 2
    if x < 5.9:
        return FLOOR
    return FLOOR + 4.05 * math.exp(-((x - 8.3) / 1.25) ** 2) if x < 8.3 else 0.35 + 4.7 * math.exp(-((x - 8.3) / 1.35) ** 2)


@figure("p4-08-balance-with-the-top", size=(FULL, H), kind="drawing",
        alt="A valley and the pass at its right side. Molecules stand on five steps of energy in the valley: 24, 12, 6, 3 and 1. Arrows up and down between the steps are marked: "
            "collisions. A thin arrow goes from the highest step over the pass: a few leave.")
def ladder(c):
    page(c, FULL, H)
    land(c, [(x, ground(x)) for x in np.linspace(0.08, 11.2, 220)], 0.2)
    for i, n in enumerate(FILLED):
        y = FLOOR + 0.12 + i * STEP
        c.segment((1.1, y), (5.7, y), color="muted", width=0.7)
        for j in range(n):
            c.circle((1.25 + 0.185 * j, y + 0.13), 0.08, n=26, color=USED, fill=tint(USED, 0.55), width=0.6)
    for i in range(4):
        y = FLOOR + 0.12 + i * STEP
        c.arrow((5.15, y + 0.12), (5.15, y + STEP - 0.05), color=FORWARD, width=1.2)
        c.arrow((5.42, y + STEP - 0.05), (5.42, y + 0.12), color=GREY, width=1.2)
    text(c, 3.35, 5.95, "collisions lift and drop all the time", FORWARD, size=SMALL)
    c.arrow((5.85, FLOOR + 0.3 + 4 * STEP), (7.6, 5.42), color=PASS, width=1.0)
    c.arrow((7.9, 5.48), (9.5, 5.1), color=PASS, width=1.0)
    text(c, 8.35, 5.95, "a few leave", PASS, size=SMALL)
    c.text((8.3, ground(8.3)), "top", pos="below", gap=5, color=PASS)
    boxed(c, 10.35, 2.6, 13.4, 5.3, "The count is right", "when the ladder is", "filled again faster", "than it empties", "at the top.", color=INK)

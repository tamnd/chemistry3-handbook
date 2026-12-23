"""P4, Chapter 8, fig:pas-not-in-balance. The crowd at each height, in balance and in a thin gas."""

from _p4_08 import BACK, FILL, FULL, INK, PASS, SMALL, USED, math, page, text, tint

from chb.figlib import figure

H = 2.7
TOP, STEP = 8, 0.36
FULL_CROWD = [math.exp(-0.36 * i) for i in range(12)]
THIN = [n * (1 - 0.42 * max(0, i - 4) / 3 if i < TOP else 0.12) for i, n in enumerate(FULL_CROWD)]


def crowd(c, x0, sizes, words, k):
    c.segment((x0, 0.7), (x0, 5.6), color=INK, width=1.0)
    for i, n in enumerate(sizes):
        y = 0.8 + i * STEP
        c.path([(x0, y), (x0 + 3.9 * n, y), (x0 + 3.9 * n, y + STEP * 0.72), (x0, y + STEP * 0.72)], closed=True, color=USED, fill=tint(USED, 0.55), width=0.7, layer=FILL)
    top = 0.8 + TOP * STEP - 0.05
    c.segment((x0 - 0.2, top), (x0 + 4.8, top), color=PASS, width=1.2, dash="dashed")
    text(c, x0 + 4.8, top, "the top", PASS, "above left", gap=3, size=SMALL)
    text(c, x0 + 2.2, 6.3, words)


@figure("p4-08-not-in-balance", size=(FULL, H), kind="drawing",
        alt="Two ladders of bars, longest at the bottom. Left, in balance: each bar is shorter than the one below by the same factor, also above the dashed line of the top. Right, in a thin gas: "
            "the bars above the line are nearly gone, and those just below it are shorter.")
def ladder(c):
    page(c, FULL, H)
    crowd(c, 1.2, FULL_CROWD, "in balance", USED)
    crowd(c, 7.9, THIN, "a thin gas", BACK)
    c.arrow((0.55, 0.9), (0.55, 4.9), color=INK, width=1.0)
    c.text((0.55, 5.0), "energy", pos="above", gap=2, size=SMALL)
    c.arrow((9.0, 4.6), (10.6, 5.1), color=BACK, width=1.4)
    text(c, 10.7, 5.1, "they leave", BACK, "right", gap=0, size=SMALL)
    text(c, 10.0, 2.95, "too few come after them", BACK, "right", gap=0, size=SMALL)

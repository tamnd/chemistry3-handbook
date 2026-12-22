"""F2, Chapter 5, fig:mak-too-small. A step of 0.01 g as a share of three portions of salt, each ten times less than the one before."""

from _f2_05 import DEEP, PUSH, WATER, crumbs, tint

from chb.figlib import WIDE, figure

STEP, MOLAR, LITRES = 0.01, 58.44, 0.100
# the first portion is that of the flask with 250 mL; the others are for 100 mL
ROWS = [("250 mL, 0.150 mol/L", 0.150 * 0.250 * MOLAR), ("100 mL, 0.0375 mol/L", 0.0375 * LITRES * MOLAR), ("100 mL, 0.00375 mol/L", 0.00375 * LITRES * MOLAR)]
SHARES = [100 * STEP / m for _, m in ROWS]
assert [round(m, 3) for _, m in ROWS] == [2.192, 0.219, 0.022] and [round(s, 1) for s in SHARES] == [0.5, 4.6, 45.6]


@figure("f2-05-too-small-to-weigh", size=(WIDE, 2.3), kind="graph",
        alt="Three bars. One step of the balance, 0.01 gram, is 0.5 percent of a portion of 2.19 grams, 4.6 percent of a portion of 0.219 grams, and 46 percent of a portion of 0.022 grams.")
def too_small(c):
    x0, k = 3.6, 0.135
    for v in (0, 10, 20, 30, 40, 50):
        c.segment((x0 + k * v, -0.35), (x0 + k * v, 4.4), color="light" if v else "ink", width=0.4)
        c.text((x0 + k * v, -0.4), f"{v}", pos="below", size="footnotesize", tick=True)
    c.text((x0 + 25 * k, -0.95), "one step of the balance, \\% of the portion", pos="below")
    for i, ((_, m), share) in enumerate(zip(ROWS, SHARES, strict=True)):
        y = 3.35 - 1.5 * i
        w = 1.5 * (m / ROWS[0][1]) ** (1 / 3)                      # a heap with the volume of the portion
        c.segment((-1.2, y), (0.8, y), color="muted", width=0.8)
        crumbs(c, -0.2, y, w, 0.34 * w)
        c.text((x0 - 0.2, y + 0.35), ("2.19 g", "0.219 g", "0.022 g")[i], pos="left")
        c.path([(x0, y), (x0 + k * share, y), (x0 + k * share, y + 0.7), (x0, y + 0.7)], closed=True, fill=DEEP if i == 0 else tint(PUSH, 0.55), color=WATER if i == 0 else PUSH, width=0.8)
        c.text((x0 + k * share + 0.1, y + 0.35), ("0.5", "4.6", "46")[i], pos="right")

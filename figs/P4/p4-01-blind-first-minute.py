"""P4, Chapter 1, fig:rat-blind-first-minute. Where the gas of the invented tablet is: on the scale, in the water, in the cup."""

from _p4_01 import CO2, FORMED, FULL, HIDDEN, MASS1, TRUE1, USED, WATER, frame, page, tint

from chb.figlib import figure

HEAVY = (CO2 - 28.96) / 24.79                          # g/L that the gas has more than air
ROWS = [(s, made * CO2 / 1e3, MASS1[0] - m, d * CO2 / 1e3, v * HEAVY) for s, made, d, _, v, m in TRUE1 if s <= 90]
for t, made, seen, wet, lies in ((10, 0.149, 0.054, 0.074, 0.022), (20, 0.265, 0.100, 0.130, 0.036), (30, 0.352, 0.143, 0.166, 0.045)):
    assert all(abs(a - b) < 6e-4 for a, b in zip(ROWS[t][1:], (made, seen, wet, lies), strict=True)), ROWS[t]


@figure("p4-01-blind-first-minute", size=(FULL, 2.55), kind="graph",
        alt="Gas in grams against the time from 0 to 90 seconds, in three layers. The lowest layer is what the scale has lost. The layer in "
            "the middle is in the water, and the thin upper layer lies in the cup. The upper edge is all that was made: it climbs steeply "
            "at once, to 0.35 g at 30 seconds, where the lowest layer has only 0.14 g.")
def blind(c):
    page(c, FULL, 2.55)
    f = frame(c, (0, 90), (0, 0.55), (1.15, 0.85, 9.7, 5.7))
    f.axes("t", "m", "s", "g", xticks=range(0, 91, 15), yticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5),
           yticklabels=["0", "0.1", "0.2", "0.3", "0.4", "0.5"], over=0.25)
    ts = [r[0] for r in ROWS]
    a = [r[2] for r in ROWS]
    b = [r[2] + r[3] for r in ROWS]
    d = [r[2] + r[3] + r[4] for r in ROWS]
    zero = [0] * len(ts)
    for low, high, colour in ((zero, a, FORMED), (a, b, WATER), (b, d, HIDDEN)):
        c.region([*f.pts(ts, high), *f.pts(ts, low)[::-1]], color=colour, k=0.72)
    c.path(f.pts(ts, a), color=FORMED, width=1.4)
    c.path(f.pts(ts, b), color=WATER, width=0.8)
    c.path(f.pts(ts, [r[1] for r in ROWS]), color=USED, width=1.4)
    c.helper(f(30, 0), f(30, ROWS[30][1]))
    for y, colour in ((ROWS[30][1], USED), (ROWS[30][2], FORMED)):
        c.point(f(30, y), color=colour, r=2.6)
    c.label(f(30, ROWS[30][1]), "0.35", pos="above left", gap=3, color=USED, tick=True)
    c.label(f(30, ROWS[30][2]), "0.14", pos="below right", gap=3, color=FORMED, tick=True)
    c.text(f(62, 0.13), "gone from the scale", pos="center")
    c.text(f(62, (a[62] + b[62]) / 2), "in the water", pos="center")
    for y, words, colour in ((ROWS[90][1] + 0.02, "all that was made", USED), ((b[90] + d[90]) / 2 - 0.025, "lies in the cup", HIDDEN)):
        c.text(f(90, y), words, pos="right", gap=6, color=colour)

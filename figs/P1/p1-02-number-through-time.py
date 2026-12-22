"""P1, Chapter 2, fig:mol-number-through-time. The number in one mole from 1910 to 2018, and a magnified piece of the line."""

import csv
from pathlib import Path

from _p1_02 import EURO1, EURO2, MARK, tint

from chb.figlib import FULL, figure

ROWS = {int(r["year"]): (float(r["N_A_1e23"]), float(r["u"])) for r in csv.DictReader(
    Path("data/P1/silicon-cell/extract/values.csv").read_text().splitlines())}
NOW = ROWS[2018][0]
assert NOW == 6.02214076
FIRST = (("1910, grains in water", 7.05, None, EURO2), ("battery, simulated", 5.99, 0.20, EURO1))
SECOND = [(f"{y}, {'silicon ball' if y in (2011, 2015) else 'all methods'}", *ROWS[y],
           MARK if y in (2011, 2015) else EURO2) for y in sorted(ROWS) if y < 2018]
WIDE, FINE = (5.6, 7.2), (6.0221400, 6.0221425)
assert round((WIDE[1] - WIDE[0]) / (FINE[1] - FINE[0]) / 1e4) == 64
K, STEP = 9.0, 0.56


@figure("p1-02-number-through-time", size=(FULL, 3.0), kind="graph",
        alt="Two number lines. The upper one goes from 5.6 to 7.2: the value of 1910 is far to the right at 7.05, and "
            "the battery is at 5.99 with a wide bar over the dashed line of today's number. The lower line is a tiny "
            "piece of it, magnified 640,000 times. The bars of 1998, 2006 and 2010 lie to the right of the dashed "
            "line, and that of 2014 ends just beside it. The bars of 2002, 2011 and 2015 cross it. The bars become shorter with time.")
def number_through_time(c):
    top = 6.6
    boxes = []
    for (a, b), marks, rows in ((WIDE, ("5.6", "6.0", "6.4", "6.8", "7.2"), FIRST),
                                (FINE, ("6.022 1400", "6.022 1405", "6.022 1410", "6.022 1415", "6.022 1420"), SECOND)):
        y0 = top - STEP * len(rows) - 0.2

        def at(v, a=a, b=b):
            return K * (v - a) / (b - a)
        c.polygon([(0, y0), (K, y0), (K, top), (0, top)], color="muted", width=0.6, fill="white")
        c.segment((at(NOW), y0), (at(NOW), top), color="ink", width=0.8, dash="dashed")
        up = not boxes                                   # the marks of the first line stand above it
        for m in marks:
            x, y = at(float(m.replace(" ", ""))), top if up else y0
            c.segment((x, y), (x, y + (0.1 if up else -0.1)), width=0.6)
            c.text((x, y + (0.12 if up else -0.12)), m, pos="above" if up else "below", gap=0.03, size="footnotesize")
        for j, (words, v, u, colour) in enumerate(rows):
            y = top - 0.38 - STEP * j
            c.text((-0.12, y), words, pos="left", gap=0, color=colour)
            if u:
                assert a <= v - u and v + u <= b
                c.segment((at(v - u), y), (at(v + u), y), color=colour, width=1.6)
            c.circle((at(v), y), 0.09, fill=colour, color=colour, width=0.5)
        boxes.append((y0, top, at(NOW)))
        top = y0 - 0.7
    low, high = boxes[0][0], boxes[1][1]
    for x in (0, K):
        c.segment((boxes[0][2], low), (x, high), color=tint("ink", 0.55), width=0.6)
    c.text((K, low - 0.2), "640,000 times finer", pos="left", gap=0, size="footnotesize")
    c.label((K / 2, boxes[1][0] - 0.55), r"N_\mathrm{A}\ (10^{23}\,\mathrm{mol^{-1}})", pos="below", gap=0.05)

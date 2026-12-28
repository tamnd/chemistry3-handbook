"""B2, Chapter 11, fig:mtc-ledger. Trays, H+ and ATP of one glucose."""

from _b2_11 import ELECTRON, PHOSPHATE, PROTON, SMALL, Plot, page, rect, say, small, tint, tray, yield_of_glucose
from chb.figlib import FULL, figure

H = 3.5


@figure("b2-11-ledger-of-one-glucose", size=(FULL, H), kind="drawing",
        alt="Three columns: glycolysis with two round trays, pyruvate to acetyl-CoA with two round trays, the citric acid cycle with six round and "
            "two square trays. Under them the hydrogen ions: 20, 20 and 72, together 112. An arrow leads through the wheel to 30.5 ATP. Two ATP and "
            "two GTP that are made directly come to it. At the bottom an axis from 28 to 36 ATP with a stripe from 30 to 34.5.")
def draw(c):
    page(c, FULL, H)
    xs = (3.35, 6.35, 9.75)
    for x, t, n in zip(xs, ("glycolysis", "to acetyl-CoA", "citric acid cycle"), (2, 2, 6), strict=True):
        say(c, x, 8.45, t)
        for k in range(n):
            tray(c, x + (0.62 * (k % 3) - (0.31 if n == 2 else 0.98)), 7.6 - 0.62 * (k // 3) - (0.31 if n == 2 else 0), True, False, 0.24, "")
    for k in range(2):
        tray(c, xs[2] + 1.1, 7.6 - 0.62 * k, True, True, 0.24, "")
    say(c, 0.3, 7.29, "trays", "right", ELECTRON)
    say(c, 12.6, 7.29, r"\textbf{12}")
    say(c, 12.6, 8.45, "sum", color="mutedtext")
    c.segment((0.3, 6.45), (13.3, 6.45), color="light", width=0.8)
    say(c, 0.3, 5.95, "H⁺", "right", PROTON)
    for x, t in zip(xs, ("20", "20", "60 + 12"), strict=True):
        say(c, x, 5.95, t)
    say(c, 12.6, 5.95, r"\textbf{112}")
    c.segment((0.3, 5.45), (13.3, 5.45), color="light", width=0.8)
    say(c, 0.3, 4.95, "made directly", "right", PHOSPHATE)
    say(c, xs[0], 4.95, "2 ATP")
    say(c, xs[2], 4.95, "2 GTP")
    say(c, 12.6, 4.95, r"\textbf{4}")
    c.segment((0.3, 4.45), (13.3, 4.45), color="ink", width=0.9)
    small(c, 1.0, 3.85, 0, 0.42)
    say(c, 2.45, 3.75, "112 H⁺ through the wheel, 3.67 for each ATP:", "right")
    say(c, 12.6, 3.75, r"\textbf{30.5}")
    say(c, 2.45, 3.2, "with the four made directly, the limit:", "right")
    say(c, 12.6, 3.2, r"\textbf{34.5}")
    p = Plot(c, (2.45, 1.05, 12.9, 2.1), (28, 36), (0, 1))
    p.axes(range(28, 37), (), "", "", left=False)
    rect(c, p.u(30), 1.05, p.u(yield_of_glucose()), 1.5, tint(PHOSPHATE, 0.7), PHOSPHATE, 1.1)
    for v, t in ((30, "measured ratios, short way"), (yield_of_glucose(), "limit, long way")):
        say(c, p.u(v), 1.85, t, size=SMALL)
    say(c, 2.2, 1.27, "ATP, a range", "left", PHOSPHATE)
    say(c, 7.7, 0.3, "ATP for one glucose", size=SMALL, color="mutedtext")

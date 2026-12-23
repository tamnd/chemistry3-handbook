"""P4, Chapter 1, fig:rat-near-and-far-points. The film near second 30 and the line through two points, at four distances."""

from _p4_01 import FULL, G1, HIDDEN, MASS1, RUN1, USED, card, frame, page, tint

from chb.figlib import figure

TRUE = 1000 * (MASS1[29] - MASS1[31]) / 2              # mg/s at second 30
assert abs(TRUE - 4.76) < 0.03
SLOPE = {h: 1000 * (G1[30 - h] - G1[30 + h]) / (2 * h) for h in (1, 5, 10, 30)}
assert [round(v, 1) for v in SLOPE.values()] == [10.0, 5.0, 5.0, 4.5]


@figure("p4-01-near-and-far-points", size=(FULL, 2.35), kind="graph",
        alt="Four small graphs of the same invented film, mass against time from second 0 to second 60. Each has a line through two "
            "readings around second 30. One second away the line is far too steep, 10.0 milligrams per second. At 5 and 10 seconds "
            "it gives 5.0, and at 30 seconds 4.5, where the line cuts across the bend. The true slope is 4.76.")
def near_and_far(c):
    page(c, FULL, 2.35)
    pts = [(t, m) for t, m in RUN1 if t <= 60 and t % 2 == 0 or t in (25, 29, 31, 35)]
    for i, (h, slope) in enumerate(SLOPE.items()):
        x0 = 1.15 + 3.13 * i
        f = frame(c, (0, 60), (148.6, 148.92), (x0, 1.6, x0 + 2.75, 5.0))
        f.axes("t" if i == 3 else "", "m" if i == 0 else "", "", "g" if i == 0 else "", xticks=(0, 30, 60),
               yticks=(148.6, 148.7, 148.8, 148.9), yticklabels=None if i == 0 else ["", "", "", ""], over=0.18)
        for t, m in pts:
            c.point(f(t, m), color=USED, hollow=True, r=0.9)
        ya, yb = G1[30 - h], G1[30 + h]
        mid = (ya + yb) / 2
        w = min(30, 0.15 / (slope / 1000))
        c.segment(f(30 - w, mid + w * slope / 1000), f(30 + w, mid - w * slope / 1000), color=HIDDEN, width=1.2)
        for t, y in ((30 - h, ya), (30 + h, yb)):
            c.point(f(t, y), color=HIDDEN, r=2.3)
        c.text((x0 + 1.5, 5.65), f"{h} s away", pos="center")
        good = h in (5, 10)
        card(c, x0 + 0.35, 0.1, x0 + 2.4, 0.72, HIDDEN if good else "muted", tint(HIDDEN, 0.9) if good else "white")
        c.text((x0 + 1.375, 0.41), f"{slope:.1f} mg/s", pos="center")

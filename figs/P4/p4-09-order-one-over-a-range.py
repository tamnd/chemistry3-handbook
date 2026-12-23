"""P4, Chapter 9, fig:alo-order-one-over-a-range. Six runs of 1921: the constant does not follow the pressure."""

from _p4_09 import COOL, FULL, GREY, HOT, INK, SMALL, frame, page, runs, text

from chb.figlib import figure

H = 2.6
MEAN = {t: sum(k for s, _, k in runs() if s == t) / 3 for t in (45, 65)}
SHARES = [(t, p, k / MEAN[t]) for t, p, k in runs()]
assert round(5.75 / 4.88, 2) == 1.18 and all(0.9 < s < 1.2 for *_, s in SHARES)


@figure("p4-09-order-one-over-a-range", size=(FULL, H), kind="graph",
        alt="The constant, divided by the mean of its temperature, against the start pressure from 0 to 100 kilopascals. Six dots lie near one, between 0.94 and 1.12. "
            "A grey dashed line from the first dot shows a step of two partners. It leaves the page at once.")
def one_over(c):
    page(c, FULL, H)
    f = frame(c, (0, 100), (0, 2.2), (1.5, 0.85, 10.3, 5.6))
    f.axes("p", r"k/\bar k", r"\mathrm{kPa}", "", xticks=(0, 20, 40, 60, 80, 100), yticks=(0, 1, 2), over=0.3)
    c.segment(f(0, 1), f(100, 1), color=INK, width=0.8, dash="dashed")
    first = SHARES[0]
    slope = first[2] / first[1]
    c.segment(f(0, 0), f(2.2 / slope, 2.2), color=GREY, width=1.6)
    text(c, *f(10.5, 1.95), "a step of two partners", GREY, "right", gap=0, size=SMALL)
    text(c, *f(10.5, 1.72), "through the first dot", GREY, "right", gap=0, size=SMALL)
    for t, p, s in SHARES:
        c.point(f(p, s), color=HOT if t == 65 else COOL, r=2.4)
    for y, t, k in ((0.62, 65, HOT), (0.36, 45, COOL)):
        c.point(f(66, y), color=k, r=2.4)
        text(c, *f(69, y), f"{t} °C, 1921", k, "right", gap=0, size=SMALL)

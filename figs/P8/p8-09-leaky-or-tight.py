"""P8, Chapter 9: how long four things need to fill a bag with a radius of 50 nm."""

from _p8_09 import BACK, EDGE, FULL, GREY, HEAD, figure, math, page, says, tint, words

DAY = 86400
TIMES = (("water", 0.5e-3, "0.5 ms"), ("urea", 0.4, "0.4 s"), ("glucose", 16 * 3600, "16 hours"), ("sodium ion", 4 * 30.4 * DAY, "4 months"))
TICKS = ((1e-3, "1 ms"), (1, "1 s"), (60, "1 min"), (3600, "1 h"), (DAY, "1 day"), (365 * DAY, "1 year"))


@figure("p8-09-leaky-or-tight", size=(FULL, 2.45), kind="graph",
        alt="Bars on an axis of time in which each step is a factor. Water fills the bag in half a millisecond, urea in 0.4 seconds, glucose in 16 hours, and "
            "a sodium ion in about four months.")
def leaky(c):
    page(c, FULL, 2.45)
    x0, x1, lo, hi = 2.4, 12.6, math.log10(1e-4), math.log10(1e8)

    def at(t):
        return x0 + (x1 - x0) * (math.log10(t) - lo) / (hi - lo)

    c.path([(x0, 1.25), (x1 + 0.35, 1.25)], arrow="->", width=1.0)
    c.segment((x0, 1.25), (x0, 5.85), width=1.0)
    for t, name in TICKS:
        c.segment((at(t), 1.17), (at(t), 5.7), color=tint(GREY, 0.6), width=0.6, layer=BACK)
        words(c, at(t), 0.9, name)
    for k, (name, t, s) in enumerate(TIMES):
        y = 5.2 - 1.05 * k
        ink = EDGE if k < 2 else HEAD
        c.path([(x0, y - 0.24), (at(t), y - 0.24), (at(t), y + 0.24), (x0, y + 0.24)], closed=True, color=ink, width=0.9, fill=tint(ink, 0.6))
        words(c, x0 - 0.15, y, name, pos="left")
        words(c, at(t) + 0.15, y, s, pos="right") if k < 3 else words(c, (x0 + at(t)) / 2, y, s)
    says(c, 13.2, 0.3, "computed from the numbers of Volume B1")

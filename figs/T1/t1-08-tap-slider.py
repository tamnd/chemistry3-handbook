"""T1, Chapter 8, Section 2. Two handles and what comes out: before and after the hot one is opened a little further."""

from _t1 import page, tint, words
from _t1_08 import COLD, GREY, HOT, panel, rect

from chb.figlib import FULL, figure

H = 2.6
T_HOT, T_COLD = 60, 10
CASES = (("before", 3.0, 5.0), ("the hot handle a little further open", 5.0, 5.0))


def mixed(hot, cold):
    return hot + cold, (T_HOT * hot + T_COLD * cold) / (hot + cold)


assert [f"{v:.4g}" for h in CASES for v in mixed(*h[1:])] == ["8", "28.75", "10", "35"]


@figure("t1-08-tap-slider", size=(FULL, H), kind="drawing",
        alt="Two cases of a tap with two handles. Before: 3 kilograms of hot water and 5 of cold water in a minute give 8 kilograms with 29 degrees Celsius. With the hot handle a little further open: 5 of hot and 5 of cold give 10 kilograms with 35 degrees. More water comes, and it is warmer.")
def way(c):
    page(c, FULL, H)
    for k, (name, hot, cold) in enumerate(CASES):
        x0 = 0.15 + 6.7 * k
        panel(c, x0, 0.15, x0 + 6.45, 6.35, name)
        flow, t = mixed(hot, cold)
        for j, (v, colour, word) in enumerate(((hot, HOT, "hot, 60 °C"), (cold, COLD, "cold, 10 °C"))):
            y = 5.05 - 1.15 * j
            c.segment((x0 + 2.4, y), (x0 + 5.4, y), width=2.4, color=tint(GREY, 0.4))
            c.segment((x0 + 2.4, y), (x0 + 2.4 + 3.0 * v / 8, y), width=2.4, color=colour)
            c.circle((x0 + 2.4 + 3.0 * v / 8, y), 0.17, width=1.1, fill="white", color=colour)
            words(c, x0 + 2.2, y, word, pos="left", colour=colour)
            words(c, x0 + 5.5, y, f"{v:g} kg", pos="right", colour=colour)
        x, y = x0 + 1.0, 0.75                                       # the stream that comes out: 0.27 cm for one kilogram
        w = 0.27 * flow
        rect(c, x, y, x + w * hot / flow, y + 2.0, colour=None, fill=tint(HOT, 0.55))
        rect(c, x + w * hot / flow, y, x + w, y + 2.0, colour=None, fill=tint(COLD, 0.55))
        rect(c, x, y, x + w, y + 2.0, width=1.0)
        words(c, x0 + 5.0, 2.2, [f"{flow:g} kg", "in a minute"])
        words(c, x0 + 5.0, 1.0, f"{t:.0f} °C", size="large")

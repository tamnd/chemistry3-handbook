"""P4, Chapter 2, fig:fad-three-views-tank-and-gas. An ideal bottle at five equal steps, and its height and the root of it."""

from _p4_02 import FORWARD, FULL, HIDDEN, WATER, bottle, frame, page

from chb.figlib import figure

LEVEL = [(1 - 0.25 * i) ** 2 for i in range(5)]
assert [round(v, 2) for v in LEVEL] == [1.0, 0.56, 0.25, 0.06, 0.0]


@figure("p4-02-three-views-tank-and-gas", size=(FULL, 3.4), kind="three-views",
        alt="Above, a bottle with a hole at five moments, at 0, a quarter, a half, three quarters and the whole of the time T. The water stands at 1, "
            "0.56, 0.25, 0.06 and 0 of the first height above the hole, and the jet gets shorter. Below left, the height against the time is a "
            "bent curve that passes a quarter at half of the time. Below right, the root of the height is a straight line that passes one half.")
def tank(c):
    page(c, FULL, 3.4)
    for i, v in enumerate(LEVEL):
        x = 0.55 + 2.62 * i
        bottle(c, x, 5.2, 1.25, 2.45, 0.25 + 2.0 * v, hole=0.25, jet=0.95 * v ** 0.5)
        c.label((x + 0.62, 4.75), ("0", r"\tfrac{1}{4}T", r"\tfrac{1}{2}T", r"\tfrac{3}{4}T", "T")[i], pos="center")
    for x0, p, name, col, mark in ((1.0, 2, "h/h_0", HIDDEN, "0.25"), (7.9, 1, "\\sqrt{h/h_0}", FORWARD, "0.5")):
        f = frame(c, (0, 1), (0, 1), (x0, 0.8, x0 + 4.6, 3.45))
        f.axes("t/T", name, xticks=(0, 0.25, 0.5, 0.75, 1), xticklabels=["0", "0.25", "0.5", "0.75", "1"], yticks=(0, 0.5, 1), yticklabels=["0", "0.5", "1"], over=0.25)
        f.curve(lambda t, p=p: (1 - t) ** p, 0, 1, color=col, width=1.7)
        for i in range(5):
            c.point(f(0.25 * i, (1 - 0.25 * i) ** p), color=WATER, r=2.0)
        c.text(f(0.5, 0.5 ** p), mark, pos="above right", gap=4, tick=True, color=col)

"""F6, Chapter 3, fig:scp-second-tree. The balance of an invented plant for exr:scp-third-pan, in grams, as if everything were dry."""

from _f6_03 import EARTH, FULL, GREEN, GREY, LEAF, SLIP, W, canvas, figure, say, tint

START, END, SALTS, GAS_IN, GAS_OUT = 10, 60, 2, 92, 67
water = (END - START) - SALTS - (GAS_IN - GAS_OUT)
assert water == 23                                   # stands in the solution, and not in the picture
BARS = (("the plant at the start", START, LEAF), ("the plant at the end", END, LEAF), ("salts from the water", SALTS, EARTH), ("carbon dioxide in", GAS_IN, GREEN), ("oxygen out", -GAS_OUT, GREY), ("water built in", None, SLIP))


@figure("f6-03-problem-second-tree", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Six level bars in grams. The plant at the start 10, the plant at the end 60, salts from the water 2, carbon dioxide in 92, oxygen out 67 to the left, water built in: a dashed bar with a question mark.")
def bars(c):
    canvas(c, FULL, 2.4)
    zero, s = 8.3, 0.043
    for k, (name, value, colour) in enumerate(BARS):
        y = 5.5 - 0.95 * k - (0.12 if k > 1 else 0)
        say(c, 0.1, y, name, pos="right")
        a, b = sorted((zero, zero + s * (value if value is not None else 45)))
        c.polygon([(a, y - 0.28), (b, y - 0.28), (b, y + 0.28), (a, y + 0.28)], color=colour, fill=tint(colour, 0.55) if value is not None else "white", width=1.0, dash="solid" if value is not None else "dashed")
        if value is None:
            say(c, (a + b) / 2, y, "?", color=SLIP, size="")
        else:
            say(c, b + 0.15 if value > 0 else a - 0.15, y, f"{abs(value)} g", pos="right" if value > 0 else "left")
    c.segment((zero, 0.2), (zero, 6.0), color=GREY, width=1.0)
    c.segment((0.1, 4.02), (W - 0.1, 4.02), color=tint(GREY, 0.5), width=0.6)

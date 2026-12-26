"""P7, Chapter 8, fig:wal-channel-with-a-gate. A sketch of a door for sodium, shut and open. Shape and number of charges are invented."""

from _p7 import CATION, GREY, STRUT, page, tint
from _p7_08 import BACK, FAT, MARK, places, sodium, water

from chb.figlib import FULL, figure


@figure("p7-08-channel-with-a-gate", size=(FULL, 2.8), kind="drawing",
        alt="The same piece of wall twice, outside above and inside below. In it stands a door made of two halves, each with two plus charges. Left, at rest: the "
            "charges are low in the wall, the gate at the lower end is shut, and sodium waits outside. Right, during a signal: the charges have moved "
            "up, the gate is open, and sodium goes in.")
def gate(c):
    page(c, FULL, 2.8)
    low, a, b, high = 1.2, 2.75, 4.7, 6.25
    for x, shut in ((3.35, True), (10.0, False)):
        water(c, x - 2.8, low, x + 2.8, a)
        water(c, x - 2.8, b, x + 2.8, high)
        water(c, x - 0.35, a, x + 0.35, b)
        for s in (-1, 1):
            c.path([(x + s * 1.05, a), (x + s * 2.8, a), (x + s * 2.8, b), (x + s * 1.05, b)], closed=True, color=None, fill=tint(FAT, 0.45), layer=BACK)
            c.rounded_rect(min(x + s * 0.3, x + s * 1.05), a - 0.25, max(x + s * 0.3, x + s * 1.05), b + 0.25, 0.2, color=GREY, width=1.0, fill=tint(GREY, 0.7))
            for y in ((3.05, 3.5) if shut else (3.95, 4.4)):
                c.text((x + s * 0.68, y), r"$+$", color=CATION)
            end = (x + s * 0.02, a - 0.05) if shut else (x + s * 0.72, a - 0.75)
            c.path([(x + s * 0.4, a - 0.05), end], color=GREY, width=4.0)
        c.text((x - 2.7, high - 0.3), STRUT + "outside", pos="right", gap=0, color="mutedtext")
        c.text((x - 2.7, low + 0.3), STRUT + "inside", pos="right", gap=0, color="mutedtext")
        if shut:
            for p in places(6, x - 2.4, b + 0.45, x + 2.4, high - 0.3, 0.7, 5, [(x - 2.0, high - 0.3), (x - 1.4, high - 0.3)]):
                sodium(c, *p, 0.15)
        else:
            for p in places(3, x - 1.2, b + 0.55, x + 2.4, high - 0.3, 0.7, 6, [(x, b + 0.6)]):
                sodium(c, *p, 0.15)
            sodium(c, x, b + 0.35, 0.15)
            c.arrow((x, b + 0.1), (x, a - 0.8), color=CATION, width=1.6, layer=MARK)
            sodium(c, x, a - 1.05, 0.15)
            sodium(c, x + 1.6, a - 1.0, 0.15)
        c.text((x, 0.65), STRUT + ("at rest: shut" if shut else "during a signal: open"))

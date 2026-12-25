"""M1, Chapter 8, fig:cei-growth-against-reversal. The two streams at a living end at three temperatures."""

from _m1_08 import FULL, ONE, TWO, W, bead, chain, figure, free, left, page, panel, words

TEMPERATURES = (380, 400, 420)
PART = [left(t) for t in TEMPERATURES]   # back : forward
assert [round(p, 2) for p in PART] == [0.68, 1.0, 1.44]


@figure("m1-08-growth-against-reversal", size=(FULL, 2.0), kind="particles",
        alt="Three panels at 380, 400 and 420 degrees Celsius. In each a chain ends in a living end, with free monomer to its right. An arrow points to the end and another one away from it. At 380 degrees the arrow to the end is wider, at 400 degrees both are the same, at 420 degrees the arrow away is wider.")
def f(c):
    page(c, FULL, 2.0)
    wide = (W - 0.2) / 3
    for k, (t, p) in enumerate(zip(TEMPERATURES, PART, strict=True)):
        x0 = 0.1 + k * wide
        panel(c, x0 + 0.05, 0.1, x0 + wide - 0.05, 4.95)
        words(c, x0 + wide / 2, 4.6, f"{t} °C")
        a = [(x0 + 0.35 + 0.29 * j, 2.45 + 0.12 * (-1) ** j) for j in range(5)]
        chain(c, a, r=0.11)
        bead(c, a[-1], "*", 0.1)
        for q in ((3.5, 3.4), (3.75, 2.75), (3.55, 2.0), (3.95, 1.35), (3.1, 1.5), (4.0, 3.75)):
            free(c, (x0 + q[0], q[1]), 0.11)
        s = x0 + 1.75
        for y, ratio, colour, a0, a1 in ((3.05, 1.0, ONE, 1.35, 0.0), (1.85, p, TWO, 0.0, 1.35)):
            h = 0.3 * ratio
            d, tip = (1 if a1 > a0 else -1), s + a1
            b = s + a0
            c.polygon([(b, y - h / 2), (tip - d * 0.42, y - h / 2), (tip - d * 0.42, y - h / 2 - 0.13), (tip, y), (tip - d * 0.42, y + h / 2 + 0.13),
                       (tip - d * 0.42, y + h / 2), (b, y + h / 2)], fill=colour, color=colour, width=0.6)
        words(c, s + 0.68, 3.72, "units come", ONE)
        words(c, s + 0.68, 1.15, "units leave", TWO)
        words(c, x0 + wide / 2, 0.5, ("the chain grows", "the length stays", "the chain opens")[k])

"""P6, Chapter 12, fig:ups-lab-sheet. The sheet of the lab with the first chain of the printed digits."""

from _p6_12 import BACK, ENERGY, FULL, GREY, MARK, SMALL, WAY, page, tint, words

from chb.figlib import figure


@figure("p6-12-lab-sheet-chain", size=(FULL, 3.5), kind="drawing",
        alt="Squared paper with a chain of 16 links that starts in the middle column and goes one line down after each link. The "
        "digits 6299011153429661 stand on the left. An even digit goes to the right, an odd one to the left. The end lies at -2.")
def f(c):
    page(c, FULL, 3.5)
    digits = "6299011153429661"
    steps = [1 if int(d) % 2 == 0 else -1 for d in digits]
    assert sum(steps) == -2
    a, x0, y0 = 0.42, 6.6, 7.75
    for i in range(-8, 9):
        c.segment((x0 + a * i, y0 - 17 * a), (x0 + a * i, y0), color=tint(WAY, 0.7), width=0.5, layer=BACK)
    for j in range(18):
        c.segment((x0 - 8 * a, y0 - a * j), (x0 + 8 * a, y0 - a * j), color=tint(WAY, 0.7), width=0.5, layer=BACK)
    for i in range(-8, 9, 2):
        words(c, x0 + a * i, y0 - 17 * a - 0.27, "0" if i == 0 else f"${i:+d}$", size=SMALL)
    words(c, x0, 8.2, "start")
    words(c, 1.9, 8.2, "digit")
    x, y = x0, y0
    c.circle((x, y), 0.1, fill="ink", color="ink", layer=MARK)
    for d, s in zip(digits, steps):
        words(c, 1.9, y - a, d, size=SMALL, color=WAY if s > 0 else ENERGY)
        c.segment((x, y), (x, y - a), color=GREY, width=0.8)
        y -= a
        c.segment((x, y), (x + a * s, y), color=WAY if s > 0 else ENERGY, width=2.4, arrow="->")
        x += a * s
    c.circle((x, y), 0.1, fill="ink", color="ink", layer=MARK)
    words(c, x - 0.25, y - 0.02, "end", pos="left")
    words(c, 10.4, 6.6, "even: right", pos="right", color=WAY)
    words(c, 10.4, 6.0, "odd: left", pos="right", color=ENERGY)
    words(c, 10.4, 4.9, "write down: $-2$", pos="right")
    words(c, 10.4, 4.3, "its square: 4", pos="right")

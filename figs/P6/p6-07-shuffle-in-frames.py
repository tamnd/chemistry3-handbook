"""P6, Chapter 7, fig:keq-shuffle. The still picture of the moving figure: 200 cards after 0, 50, 200 and 1000 steps."""

from _p6_07 import FULL, KIND, page, rect, shuffle, tint, words, count_hd, GREY, SMALL

from chb.figlib import figure

FRAMES = (0, 50, 200, 1000)
HEAPS = [shuffle(n) for n in FRAMES]
assert [count_hd(h) for h in HEAPS] == [0, 42, 88, 102]


@figure("p6-07-shuffle-in-frames", size=(FULL, 2.55), kind="drawing",
        alt="Four frames with 200 small cards each, 10 in a row. After 0 steps the upper half is HH and the lower half DD, and no card is HD. "
            "After 50 steps 42 cards are HD, after 200 steps 88, and after 1000 steps 102.")
def f(c):
    page(c, FULL, 2.55)
    w, h = 0.27, 0.185
    for i, (n, heap) in enumerate(zip(FRAMES, HEAPS)):
        x0, y0 = 0.35 + 3.32 * i, 1.35
        for m, (a, b) in enumerate(heap):
            x, y = x0 + w * (m % 10), y0 + 0.208 * (19 - m // 10)
            for k, s in enumerate((a, b)):
                c.path([(x + k * w * 0.42, y), (x + (k + 1) * w * 0.42, y), (x + (k + 1) * w * 0.42, y + h * 0.8), (x + k * w * 0.42, y + h * 0.8)],
                       closed=True, color=KIND[s], width=0.35, fill=tint(KIND[s], 0.9) if s == "H" else KIND[s])
        words(c, x0 + 5 * w, 5.95, f"{n} steps")
        words(c, x0 + 5 * w, 0.85, f"{count_hd(heap)} HD")
    rect(c, 4.1, 0.2, 4.35, 0.42, color=KIND["H"], fill=KIND["H"], k=0.9, width=0.6)
    words(c, 4.5, 0.31, "H", pos="right", size=SMALL, color=GREY)
    rect(c, 5.3, 0.2, 5.55, 0.42, color=KIND["D"], fill=KIND["D"], k=0.0, width=0.6)
    words(c, 5.7, 0.31, "D", pos="right", size=SMALL, color=GREY)
    words(c, 6.6, 0.31, "a card is two halves", pos="right", size=SMALL, color=GREY)

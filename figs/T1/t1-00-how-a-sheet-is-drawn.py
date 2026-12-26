"""T1, How to use this book, fig:t1-how-a-sheet-is-drawn. A flow sheet grows in four steps, with the syrup of Chapter 3."""

from _t1 import ENERGY, GREY, LINE, page, words
from _t1_02 import card
from _t1_flowsheet import Sheet, Streams

from chb.figlib import FULL, figure

H = 3.3
DATA = Streams({1: {"sugar": 150.0, "water": 850.0}, 2: {"water": 769.2}, 3: {"sugar": 150.0, "water": 80.8}})
DATA.close([1], [2, 3])
STEPS = ("a verb in a box", "a number for each stream", "red and wavy for energy", "a dotted line, and masses")


@figure("t1-00-how-a-sheet-is-drawn", size=(FULL, H), kind="drawing",
        alt="Four small drawings of the same thing. In the first a box has the verb boil down, with juice in, syrup out and steam out at the top. In the second the streams have the numbers 1, 2 and 3 in diamonds. In the third a red wavy arrow brings heat from below. In the fourth a dotted orange line goes round the box, and the streams have masses for one hour: 1000 kilograms of juice in, 769.2 of steam and 230.8 of syrup out.")
def grow(c):
    page(c, FULL, H)
    for k, title in enumerate(STEPS):
        x0, y0 = 0.1 + 6.7 * (k % 2), 4.3 - 4.2 * (k // 2)
        card(c, x0, y0, x0 + 6.55, y0 + 3.95)
        words(c, x0 + 0.25, y0 + 3.6, f"{k + 1}. {title}", pos="right", gap=0)
        s = Sheet(c)
        cx, cy = x0 + 3.2, y0 + 1.65
        s.unit("boil", cx, cy, "boil down", w=2.0, h=0.85, strong=k == 0)
        n = [i if k else None for i in range(4)]
        s.go(n[1], (x0 + 0.3, cy), "boil", at=0.45)
        s.go(n[2], "boil", (cx, y0 + 3.3), out="top", at=0.42)
        s.go(n[3], "boil", (x0 + 6.25, cy), at=0.55)
        masses = [f"{DATA.total(i):.1f} kg".replace("1000.0", "1000") for i in (1, 2, 3)] if k == 3 else [None] * 3
        words(c, x0 + 0.95, cy + 0.42, "juice")
        words(c, x0 + 5.35, cy + 0.42, "syrup")
        words(c, cx + 0.35, y0 + 3.05, "steam" if k < 3 else ["steam, 769.2 kg"], pos="right", gap=0)
        if k == 3:
            assert masses[1] == "769.2 kg"
            words(c, x0 + 0.95, cy - 0.5, masses[0])
            words(c, x0 + 5.45, cy - 0.5, masses[2])
        if k >= 2:
            s.go(None, (cx, y0 + 0.15), "boil", kind="energy", into="bottom")
            words(c, cx + 0.3, y0 + 0.38, "heat", pos="right", colour=ENERGY, gap=0)
        if k == 3:
            s.around("boil", pad=0.32, top=0.28, bottom=0.28)
            words(c, x0 + 6.3, y0 + 0.38, "for one hour", pos="left", colour=GREY, gap=0)
            words(c, x0 + 0.25, y0 + 0.38, "the line", pos="right", colour=LINE, gap=0)

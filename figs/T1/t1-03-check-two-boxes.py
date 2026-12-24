"""T1, Chapter 3, Section 5, check question. Three plants of two boxes. The program counts what is free at each line."""

from _t1 import arrow, page, words
from _t1_03 import block

from chb.figlib import FULL, figure

H = 3.55
# first box, second box, whole: empty numbers minus two balances
FREE = {"A": (2 - 2, 3 - 2, 3 - 2), "B": (5 - 2, 4 - 2, 2 - 2), "C": (3 - 2, 2 - 2, 3 - 2)}
assert [v.index(0) for v in FREE.values()] == [0, 2, 1] and all(v.count(0) == 1 for v in FREE.values())


@figure("t1-03-check-two-boxes", size=(FULL, H), kind="drawing",
        alt="Three plants, each with two boxes in a row and sugar in water. A: 100 kg with 10 percent enter, 20 percent stand between the boxes, 50 percent leave, and water leaves both boxes at the top. B: 100 kg with 10 percent enter a mixer, then comes a box that boils down, water leaves at the top, 60 percent leave, and a part of the thin juice goes back to the mixer without numbers. C: like A, but the feed has only 10 percent, 20 percent stand between, and the product is 50 kg with 60 percent.")
def way(c):
    page(c, FULL, H)
    rows = {"A": (7.35, ("boil", "boil"), "100 kg", "10 percent", "20 percent", None, "50 percent"),
            "B": (4.55, ("mix", "boil"), "100 kg", "10 percent", None, None, "60 percent"),
            "C": (1.1, ("boil", "boil"), None, "10 percent", "20 percent", "50 kg", "60 percent")}
    for name, (y, texts, m1, w1, w2, m3, w3) in rows.items():
        words(c, 0.4, y + 0.95, name, size="large")
        for x, t in zip((4.8, 8.6), texts):
            block(c, x, y, t, w=1.5, h=1.0)
            if t == "boil":
                arrow(c, [(x, y + 0.5), (x, y + 1.3)], "gone")
                words(c, x + 0.2, y + 1.05, "water ?", pos="right")
        arrow(c, [(1.2, y), (4.05, y)])
        arrow(c, [(5.55, y), (7.85, y)])
        arrow(c, [(9.35, y), (12.4, y)])
        words(c, 2.6, y + 0.28, m1 or "? kg")
        words(c, 2.6, y - 0.28, w1)
        words(c, 6.7, y + 0.28, "? kg")
        words(c, 6.7, y - 0.28, w2 or "? percent")
        words(c, 10.9, y + 0.28, m3 or "? kg")
        words(c, 10.9, y - 0.28, w3)
        if name == "B":
            arrow(c, [(8.6, y - 0.5), (8.6, y - 1.1), (4.8, y - 1.1), (4.8, y - 0.5)], "round")
            words(c, 6.7, y - 1.4, "goes round again: ? kg, ? percent")

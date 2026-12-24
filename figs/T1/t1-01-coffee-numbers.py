"""T1, Chapter 1. The coffee machine as a box with its five amounts. The program checks that they close."""

from _t1 import page, words
from _t1_flowsheet import Sheet, Streams

from chb.figlib import FULL, figure

H = 2.2
G = Streams({1: {"all": 300}, 2: {"all": 18}, 3: {"all": 4}, 4: {"all": 260}, 5: {"all": 54}}).close([1, 2], [3, 4, 5])


@figure("t1-01-coffee-numbers", size=(FULL, H), kind="drawing",
        alt="A box with the word brew and five numbered arrows. In: water 300 g and powder 18 g. Out: steam 4 g, coffee 260 g and wet grounds 54 g. Under the drawing: 318 g in, 318 g out.")
def way(c):
    page(c, FULL, H)
    x, y = 6.7, 2.95
    s = Sheet(c)
    s.unit("brew", x, y, "brew", w=2.2, h=1.7)
    s.go(1, (3.6, y + 0.5), "brew", f"water {G.total(1)} g", enter=0.5)
    s.go(2, (3.6, y - 0.5), "brew", f"powder {G.total(2)} g", enter=-0.5)
    s.go(3, "brew", (x, 5.0), f"steam {G.total(3)} g", out="top", kind="gone", where=(x + 0.3, 4.85, "right"))
    s.go(4, "brew", (9.8, y), f"coffee {G.total(4)} g")
    s.go(5, "brew", (x, 0.85), f"wet grounds {G.total(5)} g", out="bottom", where=(x + 0.3, 1.0, "right"))
    ins, outs = G.total(1) + G.total(2), G.total(3) + G.total(4) + G.total(5)
    assert ins == outs == 318
    words(c, 2.2, 0.35, f"in: {ins} g", colour="mutedtext")
    words(c, 11.2, 0.35, f"out: {outs} g", colour="mutedtext")

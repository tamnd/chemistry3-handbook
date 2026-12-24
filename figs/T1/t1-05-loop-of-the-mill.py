"""T1, Chapter 5, Section 1. The loop of the sugar mill of Chapter 1: pan and drum."""

from _t1 import page, words
from _t1_flowsheet import Sheet, Streams
from _t1_mill import MILL, O, S, W

from chb.figlib import FULL, figure
from chb.figlib.table import Table

H = 3.55
# the streams of the mill, with the numbers of this figure
D = Streams({"fresh": MILL[10], "back": MILL[13], "steam": MILL[11], "pan": MILL[12], "molasses": MILL[14], "raw": MILL[15]})
D.close(["fresh"], ["steam", "molasses", "raw"], 1e-9)
assert D["fresh"][O] == D["molasses"][O] == 1 and D["raw"].get(O, 0) == 0 and D["back"][S] == 6


@figure("t1-05-loop-of-the-mill", size=(FULL, H), kind="drawing",
        alt="Fresh syrup goes into the pan, steam leaves at its top. The mixture goes to the drum. Raw sugar leaves it on the right and molasses at the bottom. The rest of the syrup goes back into the pan. The table below, in tonnes for 100 tonnes of cane. Water: fresh syrup 8.0, back 2.0, steam 6.8, out of the pan 3.2, raw sugar 0.2, molasses 1.0. Sugar: 13, 6, 0, 19, 11, 2. Other: 1, 3, 0, 4, 0, 1.")
def way(c):
    page(c, FULL, H)
    s = Sheet(c)
    s.unit("pan", 4.9, 6.0, "pan", w=1.8, h=1.1)
    s.unit("drum", 8.9, 6.0, "drum", w=1.8, h=1.1)
    s.go(None, (0.9, 6.0), "pan", "fresh syrup", where=(2.4, 6.3, "center"))
    s.go(None, "pan", "drum")
    s.go(None, "drum", (12.6, 6.0), "raw sugar", where=(11.3, 6.3, "center"), colour="#9D174D")
    s.go(None, "drum", (8.9, 4.45), kind="gone", out="bottom")
    words(c, 9.1, 4.75, "molasses, a small way out", pos="right", colour="#8F5B00")
    s.go(None, "drum", "pan", out="top", into="top", via=[(8.9, 7.75), (5.3, 7.75)], kind="round", enter=0.4)
    words(c, 7.1, 8.1, "syrup goes back", colour="#6D28D9")
    s.go(None, "pan", (4.4, 8.3), out="top", leave=-0.5, colour="#6B7280")
    words(c, 4.2, 8.05, "steam", pos="left", colour="mutedtext")
    order = ["fresh", "back", "steam", "pan", "raw", "molasses"]

    def one(v):
        return "0" if not v else f"{v:.1f}"
    rows = [[one(D[n].get(k, 0)) for n in order] for k in (W, S, O)]
    Table(c, rows, head=["fresh", "back", "steam", "from the pan", "raw sugar", "molasses"], left=["water, t", "sugar, t", "other, t"], at=(2.3, 3.7), height=0.62,
          widths=[1.55, 1.45, 1.45, 2.1, 1.85, 1.85])

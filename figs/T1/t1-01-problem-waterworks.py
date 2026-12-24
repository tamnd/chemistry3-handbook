"""T1, Chapter 1, a problem. A waterworks at a lake with its numbers for one hour. Stream 5 is left out on purpose."""

from _t1 import page, words
from _t1_flowsheet import Sheet, Streams

from chb.figlib import FULL, figure

H = 2.6
T = Streams({1: {"all": 1000}, 2: {"all": 2}, 3: {"all": 1032}, 4: {"all": 12}, 5: {"all": 1020}, 6: {"all": 30}, 7: {"all": 990}})
T.close([1, 2, 6], [3]).close([3], [4, 5]).close([5], [6, 7]).close([1, 2], [4, 7])


def t(n):
    return f"{T.total(n):g} t"


@figure("t1-01-problem-waterworks", size=(FULL, H), kind="drawing",
        alt="Three boxes in a row: mix, settle, filter. In tonnes for one hour: lake water, stream 1, 1000; salt solution, stream 2, 2; cloudy water, stream 3, 1032; mud, stream 4, 12; settled water, stream 5, a question mark; wash water, stream 6, 30, on a violet arrow that goes back over the top from filter to mix; clear water, stream 7, 990.")
def way(c):
    page(c, FULL, H)
    s = Sheet(c)
    y = 2.9
    for key, x in (("mix", 3.5), ("settle", 7.0), ("filter", 10.5)):
        s.unit(key, x, y, key, w=1.6)
    s.go(1, (0.6, y), "mix", ["lake water", t(1)], where=(0.05, y + 0.85, "right"))
    s.go(2, (3.5, 0.75), "mix", ["salt solution", t(2)], into="bottom", at=0.35, where=(3.85, 1.0, "right"))
    s.go(3, "mix", "settle", ["cloudy water", t(3)], where=(5.25, y + 0.85, "center"))
    s.go(4, "settle", (7.0, 0.75), ["mud", t(4)], out="bottom", kind="gone", at=0.6, where=(7.35, 1.0, "right"))
    s.go(5, "settle", "filter", ["settled water", "?"], where=(8.75, y + 0.85, "center"))
    s.go(6, "filter", "mix", out="top", into="top", via=[(10.5, 5.2), (3.5, 5.2)], kind="round")
    words(c, 7.0, 6.0, f"wash water {t(6)}")
    s.go(7, "filter", (12.9, y), ["clear water", t(7)], where=(13.4, y + 0.85, "left"))

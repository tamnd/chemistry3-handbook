"""T1, Chapter 1. The parts of a flow sheet with their names. The plant takes salt out of a sandy salt with water."""

from _t1 import page, words
from _t1_flowsheet import Sheet, Streams

from chb.figlib import FULL, MARK, figure

H = 3.55
DATA = Streams({1: {"water": 100}, 2: {"salt": 30, "sand": 70}, 3: {"water": 110, "salt": 33, "sand": 70},
                4: {"water": 10, "salt": 3, "sand": 70}, 5: {"water": 10, "salt": 3}, 6: {"water": 90, "salt": 27}})
DATA.close([1, 2, 5], [3])
DATA.close([3], [4, 5, 6])


def note(c, text, at, to, start):
    """A name, with a thin line from `start` to the thing."""
    c.segment(start, to, color="muted", width=0.5, layer=MARK)
    words(c, *at, text, colour="mutedtext")


@figure("t1-01-parts-of-a-flow-sheet", size=(FULL, H), kind="drawing",
        alt="A flow sheet of two boxes, mix and filter, with six numbered arrows, and a table of six columns under it. Thin lines name the parts: a box has a verb, a number stands in a diamond, what goes back runs over the top, what leaves for good leaves up or down, and each diamond has its column in the table.")
def way(c):
    page(c, FULL, H)
    s = Sheet(c)
    y = 6.1
    s.unit("mix", 4.6, y, "mix")
    s.unit("filter", 8.4, y, "filter")
    s.go(1, (2.0, y + 0.22), "mix", "water", enter=0.22, at=0.45)
    s.go(2, (2.0, y - 0.32), "mix", "sandy salt", enter=-0.32, at=0.75)
    s.go(3, "mix", "filter", "cloudy brine", at=0.5)
    s.go(4, "filter", (8.4, 4.35), "wet sand", out="bottom", kind="gone", where=(8.65, 4.5, "right"), at=0.45)
    s.go(5, "filter", "mix", out="top", into="top", via=((8.4, 7.5), (4.6, 7.5)), kind="round", at=0.45)
    s.go(6, "filter", (11.2, y), "clear brine", where=(11.25, y, "right"))
    note(c, "goes back, over the top", (4.2, 8.35), (5.2, 7.52), (4.7, 8.1))
    note(c, "a box has a verb", (1.55, 7.45), (3.7, 6.5), (2.1, 7.2))
    note(c, "the number, in a diamond", (10.9, 7.6), (10.3, 6.4), (10.6, 7.35))
    note(c, "leaves for good, down", (11.65, 5.15), (8.68, 5.15), (9.95, 5.15))
    t = DATA.table(c, (2.6, 3.55), ["water", "salt", "sand"], blank="0", height=0.48, left=["water, kg", "salt, kg", "sand, kg"],
                   widths=[0.95] * 6)
    note(c, "one column for each number", (11.2, 3.75), (t.x[-1] + 0.05, 3.3), (9.7, 3.5))
    note(c, "the sum", (10.4, 1.38), (t.x[-1] + 0.05, 1.38), (9.75, 1.38))

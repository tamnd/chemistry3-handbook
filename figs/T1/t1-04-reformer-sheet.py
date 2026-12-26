"""T1, Chapter 4, Section 5. fig:rxb-reformer-sheet. Methane and steam in, five substances out, two of them measured."""

from _t1 import SUGAR, page, tint, words
from _t1_04 import TEX, mass, react
from _t1_flowsheet import Sheet

from chb.figlib import FULL, figure

H = 2.8
FEED = {"CH4": 100, "H2O": 300}
OUT = react(FEED, (78, {"CH4": -1, "H2O": -1, "CO": 1, "H2": 3}), (30, {"CO": -1, "H2O": -1, "CO2": 1, "H2": 1}))
assert OUT == {"CH4": 22, "H2O": 192, "CO": 48, "H2": 264, "CO2": 30} and abs(mass(FEED) - mass(OUT)) < 1


@figure("t1-04-reformer-sheet", size=(FULL, H), kind="drawing",
        alt="A box with a dotted line round it. 100 moles of methane and 300 moles of steam go in by two pipes. One pipe leaves with five substances in a list. Methane, 22, and carbon dioxide, 30, are in frames, because they were measured. Water, carbon monoxide and hydrogen have question marks.")
def way(c):
    page(c, FULL, H)
    s = Sheet(c)
    s.unit("box", 5.4, 3.6, ["two", "reactions"], w=2.4, h=2.6)
    s.go(1, (2.3, 4.3), "box", ["100", "methane"], enter=0.7, width=1.6, at=0.4)
    s.go(2, (2.3, 2.9), "box", ["300", "steam"], enter=-0.7, width=2.2, at=0.4)
    s.go(3, "box", (9.3, 3.6), "", width=2.4, at=0.6)
    line = s.around("box", pad=0.35)
    assert s.crossing(line) == ([1, 2], [3])
    known = {"CH4", "CO2"}
    for k, sub in enumerate(("CH4", "CO2", "H2O", "CO", "H2")):
        y = 5.6 - k
        if sub in known:
            c.rounded_rect(11.1, y - 0.36, 12.5, y + 0.36, 0.1, color=SUGAR, width=1.6, fill=tint(SUGAR, 0.92))
        words(c, 10.8, y, TEX[sub], pos="left")
        words(c, 11.8, y, str(OUT[sub]) if sub in known else "?")
    words(c, 11.2, 6.6, "in a frame: measured", colour="mutedtext")
    words(c, 2.0, 0.5, "amounts in mol", colour="mutedtext")

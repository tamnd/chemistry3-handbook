"""T1, Chapter 3, Section 3. The evaporator with its line and its table of streams."""

from _t1 import page, words
from _t1_flowsheet import Sheet, Streams
from _t1_numbers import JUICE, STEAM_OFF, SYRUP

from chb.figlib import FULL, figure

H = 2.35
data = Streams({1: JUICE, 2: SYRUP, 3: STEAM_OFF})
data.close([1], [2, 3])
assert f"{data.total(2):.1f} {data.total(3):.1f}" == "230.8 769.2"


@figure("t1-03-syrup-sheet", size=(FULL, H), kind="drawing",
        alt="Left: a box marked evaporator with a dotted line round it. Stream 1, juice, comes in from the left. Stream 2, syrup, leaves to the right. Stream 3, steam, leaves at the top. Right: a table in kilograms. Sugar: 150.0 in stream 1 and 150.0 in stream 2. Water: 850.0, 80.8 and 769.2. Sum: 1000.0, 230.8 and 769.2.")
def way(c):
    page(c, FULL, H)
    s = Sheet(c)
    s.unit("pan", 3.4, 2.6, "evaporator", w=2.1, h=1.2)
    s.go(1, (0.3, 2.6), "pan", "juice", where=(1.05, 3.15, "center"))
    s.go(2, "pan", (6.5, 2.6), "syrup", where=(5.75, 3.15, "center"))
    s.go(3, "pan", (3.4, 5.3), "steam, only water", out="top", kind="gone", where=(3.65, 5.0, "right"), at=0.55)
    box = s.around("pan", pad=0.35)
    assert s.crossing(box) == ([1], [2, 3])
    data.table(c, (8.35, 3.95), ["sugar", "water"], digits=1, height=0.6)
    words(c, 10.6, 4.35, "in kilograms", colour="mutedtext")
    words(c, 3.4, 0.9, "basis: 1000 kg of juice", colour="mutedtext")

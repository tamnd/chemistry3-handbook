"""T1, Chapter 4, Section 3. fig:rxb-propane-sheet. The box of the example with its six streams."""

from _t1 import page, words
from _t1_04 import mass, react
from _t1_flowsheet import Sheet

from chb.figlib import FULL, figure

H = 2.9
FEED = {"C3H8": 100}
OUT = react(FEED, (36, {"C3H8": -1, "C3H6": 1, "H2": 1}), (4, {"C3H8": -1, "C2H4": 1, "CH4": 1}))
assert sum(OUT.values()) == 140 and round(mass(FEED) / 1000, 2) == round(mass(OUT) / 1000, 2) == 4.41
NAMES = {"C3H8": "propane", "C3H6": "propene", "H2": "hydrogen", "C2H4": "ethene", "CH4": "methane"}


@figure("t1-04-propane-sheet", size=(FULL, H), kind="drawing",
        alt="A box with a dotted line round it. From the left 100 moles of propane go in. To the right five arrows leave: 60 of propane, 36 of propene, 36 of hydrogen, 4 of ethene and 4 of methane. Below stands that 100 moles went in and 140 came out, and that both weigh 4.41 kilograms.")
def way(c):
    page(c, FULL, H)
    s = Sheet(c)
    s.unit("box", 6.0, 4.1, ["two", "reactions"], w=2.4, h=5.0)
    s.go(1, (2.5, 4.1), "box", ["100", "propane"], width=2.2, at=0.42)
    for k, (sub, name) in enumerate(NAMES.items()):
        y = 2 - k
        s.go(k + 2, "box", (10.6, 4.1 + y), f"{OUT[sub]} {name}", leave=y, enter=y, width=1.0 + OUT[sub] / 50, at=0.55)
    line = s.around("box", pad=0.35)
    ins, outs = s.crossing(line)
    assert len(ins) + len(outs) == 6
    words(c, 2.0, 0.5, "in: 100 mol, 4.41 kg", colour="mutedtext")
    words(c, 11.0, 0.5, "out: 140 mol, 4.41 kg", colour="mutedtext")



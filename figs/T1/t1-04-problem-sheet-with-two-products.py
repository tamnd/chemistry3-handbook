"""T1, Chapter 4, problems. fig:rxb-problem-sheet-with-two-products. Ethane, ethene, methane, and hydrogen without a number."""

from _t1 import page, words
from _t1_04 import react
from _t1_flowsheet import Sheet

from chb.figlib import FULL, figure

H = 2.6
OUT = react({"C2H6": 100}, (54, {"C2H6": -1, "C2H4": 1, "H2": 1}), (8, {"C2H6": -1, "H2": -1, "CH4": 2}))
assert OUT == {"C2H6": 38, "C2H4": 54, "H2": 46, "CH4": 16}


@figure("t1-04-problem-sheet-with-two-products", size=(FULL, H), kind="drawing",
        alt="A box with a dotted line round it. 100 moles per second of ethane go in. Out come 38 of ethane, 54 of ethene, 16 of methane, and hydrogen with a question mark.")
def way(c):
    page(c, FULL, H)
    s = Sheet(c)
    s.unit("box", 6.0, 3.6, ["two", "reactions"], w=2.4, h=4.2)
    s.go(1, (2.5, 3.6), "box", ["100", "ethane"], width=2.2, at=0.42)
    for k, (sub, name) in enumerate((("C2H6", "ethane"), ("C2H4", "ethene"), ("CH4", "methane"), ("H2", "hydrogen"))):
        y = 1.65 - 1.1 * k
        s.go(k + 2, "box", (10.6, 3.6 + y), f"{'?' if sub == 'H2' else OUT[sub]} {name}", leave=y, enter=y, width=1.6, at=0.55)
    ins, outs = s.crossing(s.around("box", pad=0.35))
    assert (len(ins), len(outs)) == (1, 4)
    words(c, 1.9, 0.5, "flows in mol/s", colour="mutedtext")

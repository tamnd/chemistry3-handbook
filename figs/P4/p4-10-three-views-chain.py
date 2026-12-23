"""P4, Chapter 10, fig:whl-three-views. The reaction of 1907 as a colour, as particles and as a curve."""

from _p4_10 import FORMED, FULL, GAS, SERIES, USED, dots, frame, gas, law, page, tint, way

from chb.figlib import figure

A, B, T, X = SERIES[1]


@figure("p4-10-three-views-chain", size=(FULL, 2.5), aspect="auto", kind="three-views",
        alt="Three pictures. Left, two glass bulbs: the red-brown colour of bromine is strong at first and pale later. Middle, single atoms "
            "among molecules: a bromine atom, a hydrogen atom and a bromine atom again, with molecules of hydrogen, bromine and hydrogen "
            "bromide beside the way. Right, eight measured points of the product against the time on a curve that gets flatter.")
def views(c):
    page(c, FULL, 2.5)
    for x, words in ((2.0, "what you see"), (6.75, "what the particles do"), (11.4, "what you measure")):
        c.text((x, 6.05), words, pos="center", color="muted")
    for x in (4.15, 9.2):
        c.segment((x, 0.3), (x, 6.2), color="light", width=0.6)
    for y, k, words in ((4.4, 0.35, "at first"), (1.85, 0.85, "later")):
        c.circle((1.6, y), 0.85, width=1.0, fill=tint(GAS, k))
        c.path([(1.48, y + 0.84), (1.48, y + 1.15), (1.72, y + 1.15), (1.72, y + 0.84)], width=1.0, fill=tint(GAS, k))
        c.text((2.55, y), words, pos="right", gap=0)
    way(c, (1.6, 3.4), (1.6, 3.05))
    for x, y, who in ((5.1, 4.9, "Br"), (6.7, 3.3, "H"), (8.3, 1.4, "Br")):
        gas(c, x, y, who)
    for x, y, who, turn in ((7.0, 5.1, "H2", 20), (4.95, 3.2, "HBr", 60), (8.4, 3.6, "Br2", 40), (6.3, 1.5, "HBr", -20)):
        gas(c, x, y, who, turn=turn)
    way(c, (5.45, 4.55), (6.4, 3.6), color="accent", width=1.6)
    way(c, (6.95, 3.0), (7.95, 1.8), color="accent", width=1.6)
    f = frame(c, (0, 160), (0, 0.3), (10.05, 1.1, 12.5, 4.9))
    f.axes("t", "x", "min", "", xticks=(0, 80, 160), yticks=(0, 0.1, 0.2, 0.3), over=0.2)
    f.curve(law(A, B), color=FORMED)
    dots(c, f, T, X, USED)

"""T3, Chapter 10, fig:lca-tree. The shirt as a tree of processes, cut after three levels."""

from _t3 import GREY, ROUND, arrow, box, link, page, words

from chb.figlib import figure


@figure("t3-10-tree-of-a-shirt", size=(5.3, 3.6), kind="drawing",
        alt="At the top the shirt for 100 days. Under it three branches: cloth, 0.15 kilograms; washing, 0.9 kilowatt hours; dryer, 3.75 kilowatt hours. Under these: sewing, spinning, field; power station, water works; power station again. Under them small stubs with three dots. A dashed line below the third level says cut here. A violet arrow goes back from the lowest level to the power station.")
def fig(c):
    page(c, 5.3, 3.6)
    top = box(c, 6.73, 8.5, 4.4, 0.8, "100 days with a shirt", strong=True)
    second = [box(c, x, 6.6, w, 1.15, t) for x, w, t in ((2.7, 3.2, ["cloth", "0.15 kg"]), (7.6, 3.2, ["washing", "0.90 kWh"]), (11.6, 3.2, ["dryer", "3.75 kWh"]))]
    for b in second:
        link(c, b, top)
    low = [(1.15, 1.9, "sewing", 0), (3.2, 1.9, "spinning", 0), (5.15, 1.6, "field", 0), (7.75, 2.2, "water works", 1), (11.2, 3.2, "power station", 2)]
    boxes = [box(c, x, 4.3, w, 0.8, t) for x, w, t, _ in low]
    for b, (_, _, _, k) in zip(boxes, low):
        link(c, b, second[k])
    link(c, boxes[4], second[1])
    for x, w, _, _ in low:
        for d in (-0.35, 0.35):
            c.segment((x, 3.9), (x + d, 2.75), color=GREY, width=0.8, dash="dotted")
            words(c, x + d, 2.5, "...", colour="mutedtext")
    c.segment((0.2, 3.2), (13.2, 3.2), color="ink", width=1.2, dash="dashed")
    words(c, 0.3, 1.9, "cut here: what lies below is guessed or left out", pos="right")
    arrow(c, [(8.2, 1.2), (13.05, 1.2), (13.05, 3.9)], "round")
    words(c, 8.1, 1.2, "a branch that comes back to the power station", pos="left", colour=ROUND)
    words(c, 6.73, 0.45, "The arrows show what is delivered: upwards, to the service.", colour="mutedtext")

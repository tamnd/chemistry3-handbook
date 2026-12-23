"""P4, Chapter 14, fig:osc-closed-open. A closed flask runs down, a tank that is fed goes on."""

from _p4_14 import BACK, FILL, FORMED, FORWARD, FULL, HIDDEN, closed, column, frame, noyes, page, tint, trace

from chb.figlib import figure

SHUT, FED = closed(300, 25), noyes(1.0, 0.04, 0.05, 40, 60)


@figure("p4-14-closed-and-open", size=(FULL, 2.7), kind="drawing",
        alt="Left, a flask with a stopper, and beside it a hidden substance that swings with smaller and slower waves until it goes flat. Right, a tank "
            "with a pipe in and a pipe out, and beside it a substance that swings with equal peaks to the end of the graph.")
def pair(c):
    page(c, FULL, 2.7)
    c.segment((6.73, 0.2), (6.73, 6.7), color="light", width=0.6)
    for x, word in ((3.3, "closed: it runs down"), (10.1, "fed: it can go on")):
        c.text((x, 6.45), word, pos="center")
    c.path([(2.25, 4.2), (4.35, 4.2), (3.6, 5.35), (3.0, 5.35)], closed=True, color=None, fill=tint(FORMED, 0.75), layer=FILL)
    c.path([(3.0, 6.0), (3.0, 5.35), (2.25, 4.2), (4.35, 4.2), (3.6, 5.35), (3.6, 6.0)], width=1.0)
    c.path([(2.94, 5.85), (3.66, 5.85), (3.72, 6.15), (2.88, 6.15)], closed=True, width=0.8, fill=tint("ink", 0.5))
    c.path([(8.9, 5.25), (8.9, 4.2), (11.3, 4.2), (11.3, 5.25)], closed=True, color=None, fill=tint(FORMED, 0.75), layer=FILL)
    c.path([(8.9, 5.7), (8.9, 4.2), (11.3, 4.2), (11.3, 5.7)], width=1.0)
    c.path([(7.5, 5.95), (9.3, 5.95), (9.3, 5.4)], color=FORWARD, width=1.5, arrow="->")
    c.path([(10.9, 5.1), (12.7, 5.1), (12.7, 4.4)], color=BACK, width=1.5, arrow="->")
    c.text((7.45, 5.55), "fuel in", pos="right", gap=0, color=FORWARD)
    c.text((11.45, 5.45), "waste out", pos="right", gap=0, color=BACK)
    f = frame(c, (0, 300), (0, 0.025), (0.9, 0.95, 6.1, 3.5))
    f.axes("t", "\\mathrm{X}", "", "", xticks=(), yticks=(), over=0.15)
    trace(c, f, column(SHUT, 0), column(SHUT, 2), color=HIDDEN)
    g = frame(c, (0, 40), (0, 1), (7.5, 0.95, 12.7, 3.5))
    g.axes("t", "\\mathrm{X}", "", "", xticks=(), yticks=(), over=0.15)
    trace(c, g, column(FED, 0), column(FED, 1), color=HIDDEN)

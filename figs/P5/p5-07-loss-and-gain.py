"""P5, Chapter 7, fig:ram-gain-loss. The light loses a step to the molecule, or gains one from it."""

from _p5 import GREY, SHAKE, STRUT, TURN, page

from chb.figlib import figure


@figure("p5-07-loss-and-gain", size=(5.3, 2.75), kind="energy-profile",
        alt="Two pictures with two levels and a dashed line above. Left, loss: a filled dot in the lowest state, a long arrow up, a shorter arrow down to the upper level. Right, gain: a filled dot in the upper level, an arrow up, a longer arrow down to the lowest state. Under each: many molecules begin here, and few molecules begin here.")
def both(c):
    page(c, 5.3, 2.75)
    low, high = 1.35, 2.35
    for x, start, end, top, name, words, colour in ((3.4, low, high, 5.1, "loss side", "many begin here", SHAKE), (10.0, high, low, 6.1, "gain side", "few begin here", TURN)):
        for y in (low, high):
            c.segment((x - 2.4, y), (x + 1.9, y), width=1.6)
        c.segment((x - 1.1, top), (x + 1.4, top), color=GREY, width=1.1, dash="dashed")
        c.arrow((x - 0.7, start), (x - 0.7, top), width=1.5)
        c.arrow((x + 1.0, top), (x + 1.0, end), color=colour, width=1.5)
        c.circle((x - 1.6, start), 0.12, color="ink", fill="ink", width=0.5)
        c.text((x - 2.4, start - 0.3), STRUT + words, pos="right", size="small", gap=0)
        c.text((x - 0.8, 3.75), STRUT + "in", pos="left", size="small", gap=0)
        c.text((x + 1.1, 3.75), STRUT + "out", pos="right", size="small", color=colour, gap=0)
        c.text((x, 0.5), STRUT + name, color=colour)
    for x in (5.4, 12.0):
        c.text((x, low), "$v = 0$", pos="right", size="small", gap=0)
        c.text((x, high), "$v = 1$", pos="right", size="small", gap=0)

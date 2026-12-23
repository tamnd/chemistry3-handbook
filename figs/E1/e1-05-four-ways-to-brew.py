"""E1, Chapter 5, fig:tea-four-ways. Pot, filter, espresso and cold brew: powder, water and time."""

from _e1_05 import COFFEE, MILD, WATER, lines, mug, page, quad, say

from chb.figlib import FULL, figure

GROUNDS = "#3B2412"


@figure("e1-05-four-ways-to-brew", size=(FULL, 2.35), kind="drawing",
        alt="Four drawings. Pot: powder lies in hot water for four minutes. Filter: hot water runs through powder in a paper cone for some minutes. Espresso: a pump pushes water "
            "through a thin cake of fine powder in half a minute. Cold brew: coarse powder stands in cold water for a night.")
def ways(c):
    page(c, FULL, 2.35)
    x = 1.55
    quad(c, x - 0.75, 1.75, x + 0.75, 3.95, fill=MILD)
    quad(c, x - 0.75, 1.75, x + 0.75, 2.2, fill=GROUNDS)
    c.path([(x - 0.75, 4.4), (x - 0.75, 1.75), (x + 0.75, 1.75), (x + 0.75, 4.4)], width=1.4)
    c.path([(x + 0.75, 4.0), (x + 1.15, 3.9), (x + 1.15, 2.6), (x + 0.75, 2.5)], width=1.6)
    x = 4.95
    c.path([(x - 0.95, 4.4), (x + 0.95, 4.4), (x + 0.14, 3.1), (x - 0.14, 3.1)], closed=True, color="ink", width=1.2, fill="white")
    c.path([(x - 0.75, 4.1), (x + 0.75, 4.1), (x + 0.14, 3.15), (x - 0.14, 3.15)], closed=True, color=None, fill=GROUNDS)
    c.path([(x - 0.88, 4.32), (x + 0.88, 4.32), (x + 0.75, 4.1), (x - 0.75, 4.1)], closed=True, color=None, fill=WATER)
    c.segment((x, 3.1), (x, 2.55), color=MILD, width=2)
    mug(c, x, 1.75, 1.35, 1.2, 0.62, MILD)
    x = 8.3
    quad(c, x - 0.95, 4.1, x + 0.95, 4.55, fill=WATER, colour="ink", width=1.2)
    quad(c, x - 0.7, 3.65, x + 0.7, 4.0, fill=GROUNDS, colour="ink", width=1.2)
    c.segment((x + 0.7, 3.82), (x + 1.6, 3.82), width=3)
    for dx in (-0.4, 0, 0.4):
        c.arrow((x + dx, 5.05), (x + dx, 4.6), width=1.1)
    c.segment((x, 3.62), (x, 2.4), color=COFFEE, width=2)
    mug(c, x, 1.75, 0.95, 0.85, 0.65, COFFEE)
    x = 11.8
    quad(c, x - 0.8, 1.75, x + 0.8, 4.05, fill=MILD)
    quad(c, x - 0.8, 1.75, x + 0.8, 2.3, fill=GROUNDS)
    c.path([(x - 0.8, 4.35), (x - 0.8, 1.75), (x + 0.8, 1.75), (x + 0.8, 4.35)], color="muted", width=1.4)
    c.segment((x - 0.9, 4.4), (x + 0.9, 4.4), color="muted", width=3)
    for x, a, b, d in ((1.6, "pot", "powder in hot water,", "about 4 minutes"), (4.95, "filter", "water runs through,", "some minutes"),
                       (8.3, "espresso", "a pump pushes,", "about half a minute"), (11.75, "cold brew", "powder in cold water,", "a whole night")):
        say(c, x, 5.5, a, "accent")
        lines(c, x, 1.25, (b, d), step=0.45)

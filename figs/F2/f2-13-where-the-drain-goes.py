"""F2, Chapter 13, fig:was-drain. From the sink to the river: what each part of a treatment plant holds back, and what passes it."""

from _f2_13 import BLUE, GOOD, STEEL, WATER, WOOD, sink, tap, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-13-where-the-drain-goes", size=(FULL, 2.75), kind="map",
        alt="A way from left to right: a sink, a screen, a settling tank, a tank with air bubbles and microorganisms, and a river with a fish. Under the screen stands: leaves stay. "
            "Under the settling tank: sand and sludge stay. Under the third tank: sugar and soap are eaten. A blue line runs through all of them into the river, and a side branch of it "
            "goes down into the sludge of the third tank. The sentence below: salt goes through; copper ends in the sludge or in the river.")
def drain(c):
    c.view(0, 13.4, 0, 6.1)
    top, low = 4.6, 2.75
    m, y = sink(c, 0.3, 1.7, top + 0.55, 0.7)
    tap(c, 1.95, top + 0.55, 0.65, 0.75)
    c.path([(m, y), (m, 3.7), (2.6, 3.7)], color=STEEL, width=4.6)
    for x0, x1 in ((2.6, 4.3), (4.9, 7.2), (7.8, 10.2)):
        c.polygon([(x0, low), (x1, low), (x1, 4.2), (x0, 4.2)], fill=tint(WATER, 0.82), color=None)
        c.path([(x0, top), (x0, low), (x1, low), (x1, top)], width=1.2)
    for x in (4.3, 7.2, 10.2):
        c.segment((x, 3.7), (x + 0.6, 3.7), color=STEEL, width=4.6)
    for i in range(6):
        c.segment((3.2 + 0.14 * i, low + 0.05), (3.35 + 0.14 * i, top), color=STEEL, width=1.2)
    c.path([(4.95, low + 0.05), (5.4, low + 0.35), (6.1, low + 0.42), (6.8, low + 0.3), (7.15, low + 0.05)], closed=True, fill=tint(WOOD, 0.4), color=None)
    c.polygon([(7.85, low + 0.05), (10.15, low + 0.05), (10.15, low + 0.25), (7.85, low + 0.25)], fill=tint(WOOD, 0.4), color=None)
    for i in range(14):
        x, v = 7.95 + 1.6 * ((i + 0.5) / 14), low + 0.42 + 0.95 * ((0.5 + 0.618034 * i) % 1)
        c.circle((x, v), 0.08, fill="white", color=WATER, width=0.6)
        c.rounded_rect(x + 0.14, v + 0.05, x + 0.34, v + 0.15, 0.04, fill=GOOD, color=None)
    c.path([(10.8, 4.1), (11.3, 4.2), (11.9, 4.05), (12.5, 4.2), (13.3, 4.08), (13.3, low), (10.8, low)], closed=True, fill=tint(WATER, 0.7), color=None)
    c.path([(12.75, 3.1), (12.4, 3.3), (12.0, 3.1), (11.75, 3.3), (11.8, 2.9), (12.0, 3.1), (12.4, 2.92)], closed=True, fill=tint(STEEL, 0.3), color=STEEL, width=0.8)
    c.path([(m, 3.7), (2.5, 3.7), (13.1, 3.7)], color=BLUE, width=1.9, arrow="->")
    c.path([(9.93, 3.7), (9.93, 3.08)], color=BLUE, width=1.6, arrow="->")
    for x, lines, colour in ((1.0, ["sink"], "ink"), (3.45, ["screen:", "leaves stay"], "ink"), (6.05, ["settling:", "sand and", "sludge stay"], WOOD), (9.0, ["microorganisms:", "sugar and soap", "are eaten"], GOOD), (12.1, ["river"], WATER)):
        words(c, x, 2.35, lines)
    words(c, 6.7, 0.42, "Salt goes through. Copper ends in the sludge or in the river.", color=BLUE)

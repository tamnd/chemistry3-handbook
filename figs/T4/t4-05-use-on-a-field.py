"""T4, Chapter 5: harvest against fertilizer on a model field"""

from _t4_05 import curve, figure, FULL, GONE, GREY, harvest, LEAF, page, plot, rect, says, tint, words

H = 2.7


@figure("t4-05-use-on-a-field", size=(FULL, H), kind="graph", aspect="auto",
        alt="Harvest against fertilizer. The curve starts at 25 kg and bends: 73 at 100, 96 at 200 and 106 at 300. The surplus above it grows from 27 over 104 to 194 kg, and the use falls from 73 over 48 to 35 percent.")
def f(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.7, 10.4, 5.85), (0, 300), (0, 300), (0, 50, 100, 150, 200, 250, 300), (0, 100, 200, 300), "fertilizer, kg of nitrogen per hectare", "nitrogen, kg per hectare")
    curve(c, at, harvest, 0, 300, LEAF, 2.4)
    c.segment(at(0, 0), at(300, 300), color=GREY, width=1.2, dash="dashed")
    for x in (100, 200, 300):
        u, v = at(x, 0)[0] - 0.11, at(x, 0)[0] + 0.11
        rect(c, u, at(0, 0)[1], v, at(0, harvest(x))[1], colour=LEAF, width=0.7, fill=tint(LEAF, 0.5))
        rect(c, u, at(0, harvest(x))[1], v, at(0, x)[1], colour=GONE, width=0.7, fill=tint(GONE, 0.55))
    words(c, *at(215, 268), "put on", pos="left", colour="mutedtext")
    words(c, *at(28, 78), "harvest", pos="right", colour=LEAF)
    words(c, 10.7, 5.6, "surplus", pos="right", colour=GONE)
    for k, x in enumerate((100, 200, 300)):
        words(c, 10.7, 5.15 - 0.45 * k, f"{x}: {x - harvest(x):.0f} kg", pos="right", colour=GONE)
    words(c, 10.7, 3.65, "use", pos="right", colour=LEAF)
    for k, x in enumerate((100, 200, 300)):
        words(c, 10.7, 3.2 - 0.45 * k, f"{x}: {100 * harvest(x) / x:.0f} \\%", pos="right", colour=LEAF)
    says(c, 13.3, 0.3, "model with our round numbers")

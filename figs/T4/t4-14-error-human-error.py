"""T4, Chapter 14, fig:rtk-error-human-error. The wrong idea, one arrow at one person, and the same person with what stood open behind him."""

from _t4_14 import BACK, ENERGY, FULL, GREY, MARK, RIGHT, WRONG, arrow, figure, layer, math, node, page, peg, tint, words


@figure("t4-14-error-human-error", size=(FULL, 2.6), kind="drawing",
        alt="Left the idea: one arrow goes from a person to a bang. Right what reports find: behind the same person stand four open doors, the alarm was off, nobody had been trained, the part was old, the plan for the town was missing. All of them lead to the bang.")
def views(c):
    page(c, FULL, 2.6)
    for x0, x1, title, col in ((0.1, 5.1, "the idea", WRONG), (5.3, 13.45, "what the reports find", RIGHT)):
        c.rounded_rect(x0, 0.1, x1, 6.45, 0.15, color=col, width=1.1, fill=tint(col, 0.96), layer=BACK)
        words(c, (x0 + x1) / 2, 6.05, title, colour=col)

    def bang(x, y):
        pts = [(x + (0.55 if k % 2 else 0.3) * math.cos(k * math.pi / 8), y + (0.55 if k % 2 else 0.3) * math.sin(k * math.pi / 8)) for k in range(16)]
        c.path(pts, closed=True, color=ENERGY, width=1.2, fill=tint(ENERGY, 0.6), layer=MARK)

    peg(c, 1.2, 2.6, 1.3, GREY)
    c.path([(1.9, 3.3), (3.4, 3.3)], color="ink", width=1.6, arrow="->")
    bang(4.2, 3.3)
    words(c, 2.6, 1.2, ["\"He made a mistake.\"", "The story ends here."])
    end = (12.6, 3.3)
    bang(*end)
    for i, t in enumerate(("the alarm was off", "nobody had been trained", "the part was old", "no plan for the town")):
        y = 5.25 - 0.95 * i
        node(c, 7.45, y, t, 3.9, 0.7)
        c.path([(9.42, y), (11.95, 3.3 + 0.12 * (1.5 - i))], color="ink", width=1.0, arrow="->")
    peg(c, 8.6, 0.6, 1.0, GREY)
    c.path([(9.0, 1.1), (12.2, 2.75)], color="ink", width=1.0, arrow="->")
    words(c, 7.0, 1.1, "and a mistake", pos="center")

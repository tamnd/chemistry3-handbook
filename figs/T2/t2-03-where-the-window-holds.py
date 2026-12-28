"""T2, Chapter 3, fig:cdc-where-the-window-holds. The share of each layer in the resistance of a window."""

from _t2_03 import FULL, GREY, ONE, TWO, WATER, figure, graph, page, rect, says, words


@figure("t2-03-where-the-window-holds", size=(FULL, 2.3), kind="graph",
        alt="Two bars of the same length. For one pane: 74 percent air inside, 2 percent glass, 24 percent air outside. For two panes: 35 percent air "
            "inside, 1 percent glass, 51 percent gap, 1 percent glass, 11 percent air outside.")
def views(c):
    page(c, FULL, 2.3)
    x0, w = 2.6, 10.2
    for y, name, parts in ((3.6, "one pane", ONE), (1.7, "two panes", TWO)):
        words(c, 2.4, y + 0.45, name, pos="left")
        x = x0
        for i, r in enumerate(parts):
            share = r / sum(parts)
            glass = r == 0.004
            rect(c, x, y, x + share * w, y + 0.9, colour="ink" if glass else WATER, fill="ink" if glass else WATER, k=0.1 if glass else (0.75, 0, 0.88)[min(i % 4, 2)],
                 width=0.7)
            if glass:
                m = x + share * w / 2
                c.segment((m, y), (m, y - 0.25), color=GREY, width=0.6)
                words(c, m, y - 0.45, f"glass {100 * share:.0f} %".replace("%", r"\%"))
            else:
                words(c, x + share * w / 2, y + 0.45, f"{100 * share:.0f} %".replace("%", r"\%"))
                words(c, x + share * w / 2, y + 1.2, "air inside" if i == 0 else "gap" if i == 2 and len(parts) == 5 else "air outside", colour=WATER)
            x += share * w
    words(c, 7.7, 0.45, "share of the whole resistance")
    says(c, 13.2, 0.25, "computed")

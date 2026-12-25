"""O3, Chapter 8, fig:kie-problem-areas. The areas of four lines before the reaction and in the rest."""

from _o3_08 import FULL, GREY, HEAVY, figure, graph, model, page, say, tint
BEFORE, REST = (1000, 987, 1012, 995), (1000, 1077, 1049, 995)
NAMES = ("reference", "second", "third", "fourth")


@figure("o3-08-problem-rich-rest", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Pairs of bars for four carbon atoms. Before the reaction the areas are 1000, 987, 1012 and 995, in the rest 1000, 1077, 1049 and 995. "
            "The axis starts at 900.")
def rich_rest(c):
    page(c, FULL, 2.7)
    f = graph(c, (1.3, 1.3, 13.0, 5.7), (0, 4), (900, 1100), "", "area", [], [900, 950, 1000, 1050, 1100], xl=[])
    for k in range(4):
        x = f(k + 0.5, 0)[0]
        for s, v, ink, dx in ((-1, BEFORE[k], GREY, 0.42), (1, REST[k], HEAVY, 0.42)):
            y0, y1 = f(0, 900)[1], f(0, v)[1]
            c.polygon([(x + s * dx - 0.38, y0), (x + s * dx + 0.38, y0), (x + s * dx + 0.38, y1), (x + s * dx - 0.38, y1)], fill=tint(ink, 0.6 if s < 0 else 0.45),
                      color=ink, width=0.9)
            c.text((x + s * dx, y1), f"${v}$", pos="above", gap=2)
        say(c, x, 0.9, NAMES[k])
    for x, t, ink in ((4.6, "before", GREY), (7.0, "in the rest", HEAVY)):
        c.polygon([(x, 6.05), (x + 0.4, 6.05), (x + 0.4, 6.35), (x, 6.35)], fill=tint(ink, 0.6), color=ink, width=0.9)
        say(c, x + 0.55, 6.2, t, pos="right")
    say(c, 1.3, 0.35, "The axis starts at 900.", "mutedtext", "right")
    model(c, 12.95, 6.2)

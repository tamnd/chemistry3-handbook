"""F6, Chapter 11, fig:irb-two-tenants. The roads from radium and from thorium through the table, down to the place of lead."""

from _f6_11 import FULL, GREEN, GREY, Graph, INK, RED, SOURCE, TODAY, bold, figure, page, rect, say

RADIUM = ((88, 226), (86, 222), (84, 218), (82, 214), (83, 214), (84, 214), (82, 210), (83, 210), (84, 210), (82, 206))
THORIUM = ((90, 232), (88, 228), (89, 228), (90, 228), (88, 224), (86, 220), (84, 216), (82, 212), (83, 212), (84, 212), (82, 208))


@figure("f6-11-place-with-two-tenants", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="A graph with the place in the table from 81 to 91 on the lower axis and the atomic weight from 204 to 234 on the side. A red zigzag goes from radium, place 88 and weight 226, down to place 82 with 206. A green zigzag goes from thorium, place 90 and weight 232, down to place 82 with 208. "
            "The column of the place 82 is shaded, and a dashed line marks common lead at 207.2.")
def tenants(c):
    page(c, FULL, 3.4)
    g = Graph(c, (1.1, 1.25, 13.2, 8.0), (80.4, 91.4), (203.5, 234.5))
    rect(c, g.x(81.6), 1.25, g.x(82.4), 8.0, None, "#E8EEF9", 0)
    g.frame((206, 210, 214, 218, 222, 226, 230, 234), ((82, "82"), (84, "84"), (86, "86"), (88, "88"), (90, "90")))
    say(c, g.x(82), 7.6, bold("lead"), color=SOURCE)
    for road, col in ((THORIUM, GREEN), (RADIUM, RED)):
        for p, q in zip(road, road[1:]):
            (a, b), (d, e) = g.at(*p), g.at(*q)
            r = ((d - a) ** 2 + (e - b) ** 2) ** 0.5
            c.path([(a + 0.13 * (d - a) / r, b + 0.13 * (e - b) / r), (d - 0.15 * (d - a) / r, e - 0.15 * (e - b) / r)], color=col, width=1.4, arrow="->")
        for p in road:
            c.circle(g.at(*p), 0.1, n=30, color=col, fill=col)
    say(c, g.x(88) - 0.2, g.y(226) + 0.25, bold("radium") + " 226", pos="left", color=RED)
    say(c, g.x(90) - 0.25, g.y(232) + 0.1, bold("thorium") + " 232", pos="left", color=GREEN)
    say(c, g.x(82) - 0.25, g.y(208) + 0.12, "208", pos="left", color=GREEN)
    say(c, g.x(82) - 0.25, g.y(206) - 0.15, "206", pos="left", color=RED)
    c.segment((g.x(81.5), g.y(207.2)), (g.x(84.4), g.y(207.2)), color=INK, width=1.1, dash="dashed")
    say(c, g.x(84.5), g.y(207.2), "common lead, 207.2", pos="right")
    say(c, g.x(87), g.y(215.2), ["two places back, 4 lighter:", "an alpha particle goes out"], pos="right", color=GREY)
    say(c, g.x(87), g.y(210.6), ["one place on, same weight:", "a beta ray goes out"], pos="right", color=GREY)
    say(c, 0.4, 8.3, "atomic weight", pos="right", color=GREY)
    say(c, 7.1, 0.35, "place in the table", color=GREY)

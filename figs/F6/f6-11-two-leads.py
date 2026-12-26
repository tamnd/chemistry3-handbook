"""F6, Chapter 11, fig:irb-two-leads. The atomic weight of lead from five ores and from a shop, Richards and Lembert 1914."""

from _f6_11 import FULL, GREY, Graph, INK, SOURCE, dot, figure, page, say

LEADS = (("North Carolina, uraninite", 206.40), ("Joachimsthal, pitchblende", 206.57), ("Colorado, carnotite", 206.59), ("Ceylon, thorianite", 206.82), ("England, pitchblende", 206.86), ("common lead", 207.15))


@figure("f6-11-two-leads", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="Six rows with a dot on a scale of atomic weight from 206.0 to 207.3. North Carolina 206.40, Joachimsthal 206.57, Colorado 206.59, Ceylon 206.82, England 206.86, and common lead 207.15. A dashed line goes down through the dot of common lead, and all others lie to the left of it.")
def leads(c):
    page(c, FULL, 2.45)
    g = Graph(c, (4.7, 1.15, 13.1, 6.0), (206.0, 207.3), (0, 6))
    g.frame((), ((206.0, "206.0"), (206.2, "206.2"), (206.4, "206.4"), (206.6, "206.6"), (206.8, "206.8"), (207.0, "207.0"), (207.2, "207.2")))
    c.segment((g.x(207.15), 1.15), (g.x(207.15), 6.0), color=GREY, width=1.0, dash="dashed")
    for k, (name, m) in enumerate(LEADS):
        y = g.y(5.5 - k)
        c.segment((4.7, y), (13.1, y), color="#E5E7EB", width=0.6)
        say(c, 4.5, y, name, pos="left")
        dot(c, g.x(m), y, r=0.11)
        say(c, g.x(m) - 0.22, y + 0.2, f"{m:.2f}", pos="left", color=SOURCE)
    say(c, 8.9, 0.35, "atomic weight, as printed in 1914", color=GREY)

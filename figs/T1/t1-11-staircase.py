"""T1, Chapter 11, Section 4. The rounds of the reactants as a staircase between the plant's line and the line of equal numbers."""

from _t1 import page, words
from _t1_05 import plot
from _t1_11 import END, REACT, RED, ROUND, once, stairs

from chb.figlib import FULL, figure

H = 3.55


def g(x):
    return once((x, 0))[0]


assert abs(g(0) - 77.22) < 1e-9 and abs(g(1) - g(0) - 0.78) < 1e-9 and abs(g(END[0]) - END[0]) < 1e-9


@figure("t1-11-staircase", size=(FULL, H), kind="graph",
        alt="Guess to the right, what comes back upwards. The steep line of equal numbers starts at zero. The plant's line starts at 77.2 and is less steep. Between them a staircase climbs from an empty loop: up to 77.2, across, up to 137.5, across, up to 184.4, and so on with smaller and smaller stairs up to the crossing at 351 mol.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.35, 1.2, 8.55, 7.8), (0, 400), (0, 400), (0, 100, 200, 300, 400), (0, 100, 200, 300, 400), "guess, mol", "comes back, mol")
    c.path([at(0, 0), at(400, 400)], color="muted", width=1.6)
    c.path([at(0, g(0)), at(400, g(400))], color=REACT, width=2.0)
    stairs(c, at, g, 0.0, 9, ROUND, 1.5)
    c.circle(at(*[END[0]] * 2), 0.12, color=RED, fill="white", width=1.6)
    x = 9.1
    words(c, x, 7.2, ["the line of equal numbers:", "what comes back", "is what I guessed"], pos="right", gap=0, colour="mutedtext")
    words(c, x, 5.45, ["the plant's line:", "0.78 more for each 1 more"], pos="right", gap=0, colour=REACT)
    words(c, x, 4.1, ["one round: up to the", "plant's line, then across"], pos="right", gap=0, colour=ROUND)
    words(c, x, 2.75, ["the crossing at 351 mol:", "the end of all rounds"], pos="right", gap=0, colour=RED)
    for k, (u, v) in enumerate(((0, 40), (38, 77.2)), 1):
        words(c, at(u, v)[0] + (0.25 if k == 1 else 0), at(u, v)[1] + (0 if k == 1 else 0.27), str(k), colour=ROUND)

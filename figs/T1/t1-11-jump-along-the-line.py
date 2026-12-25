"""T1, Chapter 11, Section 4. Two rounds of the reactants give two points, and the line through them gives the end."""

from _t1 import page, words
from _t1_05 import plot
from _t1_11 import END, REACT, RED, ROUND, once, stairs

from chb.figlib import FULL, figure

H = 3.4
X0 = 0.0
X1 = G0 = once((X0, 0))[0]
G1 = once((X1, 0))[0]
Q = (G1 - G0) / (X1 - X0)
STAR = X1 + (G1 - X1) / (1 - Q)
assert abs(STAR - END[0]) < 1e-9 and [round(v, 2) for v in (G0, G1)] == [77.22, 137.45]


@figure("t1-11-jump-along-the-line", size=(FULL, H), kind="graph",
        alt="The same axes. The first two rounds are drawn as two stairs, and their upper corners are two points: guess 0 came back as 77.2, and guess 77.2 came back as 137.5. A dashed line through the two points runs on to the crossing with the line of equal numbers at 351 mol. An arrow along it is called the jump.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.35, 1.2, 8.4, 7.4), (0, 400), (0, 400), (0, 100, 200, 300, 400), (0, 100, 200, 300, 400), "guess, mol", "comes back, mol")
    c.path([at(0, 0), at(400, 400)], color="muted", width=1.6)
    stairs(c, at, lambda x: once((x, 0))[0], 0.0, 2, ROUND, 1.3)
    c.path([at(X0, G0), at(STAR, STAR)], color=RED, width=1.6, dash="dashed")
    dx, dy = -0.32, 0.36
    p, q = at(X1 + 25, G1 + 25 * Q), at(STAR - 30, STAR - 30 * Q)
    c.arrow((p[0] + dx, p[1] + dy), (q[0] + dx, q[1] + dy), color=RED, width=2.0)
    words(c, *at(165, 290), "the jump", colour=RED)
    for u, v in ((X0, G0), (X1, G1)):
        c.circle(at(u, v), 0.12, color=REACT, fill=REACT)
    c.circle(at(STAR, STAR), 0.13, color=RED, fill="white", width=1.6)
    x = 9.0
    words(c, x, 6.6, ["first round:", "0 comes back as 77.2"], pos="right", gap=0, colour=REACT)
    words(c, x, 5.2, ["second round:", "77.2 comes back as 137.5"], pos="right", gap=0, colour=REACT)
    words(c, x, 3.6, ["the line through both", "points crosses at 351:", "the end of all rounds"], pos="right", gap=0, colour=RED)

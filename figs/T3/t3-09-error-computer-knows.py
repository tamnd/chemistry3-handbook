"""T3, Chapter 9, fig:dlt-error-computer-knows. A program that learned on one family of molecules guesses well inside that family and
badly outside it. Across: the program's guess. Up: the truth. Points inside the family hug the diagonal; points outside scatter far from
it. All points are invented and name no substance."""

from _t3 import GREY, WATER, page, says, words
from _t3_09 import ASK, Paper
from chb.figlib import figure

# invented points: (guess, truth). Inside the family, the guess tracks the truth; outside, it does not.
INSIDE = [(0.08, 0.10), (0.20, 0.17), (0.33, 0.36), (0.46, 0.44), (0.58, 0.61), (0.71, 0.68), (0.84, 0.86), (0.92, 0.90)]
OUTSIDE = [(0.15, 0.78), (0.30, 0.88), (0.44, 0.12), (0.62, 0.20), (0.75, 0.90), (0.88, 0.25), (0.22, 0.55), (0.68, 0.48)]


@figure("t3-09-error-computer-knows", size=(5.3, 3.0), kind="graph", aspect="auto",
        alt="A square graph. Across: the program's guess, from zero to one. Up: the truth, from zero to one. A diagonal line marks a "
            "perfect guess. Filled dots for molecules inside the family the program learned on sit close to the line. Hollow rings for "
            "molecules outside that family scatter far from it, some guessed low when the truth is high and the other way round. All "
            "points invented.")
def computer_knows(c):
    page(c, 5.3, 3.0)
    p = Paper(c, (2.4, 7.4), (1.7, 6.7), (0, 1), (0, 1))
    p.bottom([0, 0.5, 1], names=["0", "0.5", "1"], says="the program's guess")
    p.left([0, 0.5, 1], names=["0", "0.5", "1"], says="the truth")
    p.line(lambda x: x, colour=GREY, width=1.0, dash="dashed")
    for g, t in INSIDE:
        c.circle(p.at(g, t), 0.1, fill=ASK, color=ASK, width=1.0)
    for g, t in OUTSIDE:
        c.circle(p.at(g, t), 0.1, fill=None, color=WATER, width=1.4)
    words(c, 9.0, 5.6, ["inside the family", "it learned on:", "the guess tracks", "the truth"], colour=ASK, size="small")
    words(c, 9.0, 2.6, ["outside it:", "the guess", "wanders"], colour=WATER, size="small")
    says(c, 13.2, 0.4, "invented points, no substance")

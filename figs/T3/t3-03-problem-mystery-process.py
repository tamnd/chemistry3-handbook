"""T3, Chapter 3, fig:cta-mystery. Four invented processes with three shares each."""

from _t3 import GONE, MASS, page, says, words
from _t3_03 import Paper, bar

from chb.figlib import figure

FOUR = {"A": (95, 45, 43), "B": (92, 80, 40), "C": (50, 80, 40), "D": (92, 80, 74)}     # yield, atom economy, reaction mass efficiency


@figure("t3-03-problem-mystery-process", size=(5.3, 3.0), kind="graph",
        alt="Four groups of three bars: yield, atom economy and reaction mass efficiency in percent. A: 95, 45, 43. B: 92, 80, 40. C: 50, 80, 40. D: 92, 80, 74.")
def mystery(c):
    page(c, 5.3, 3.0)
    f = Paper(c, (1.4, 13.0), (1.7, 6.3), (0, 4), (0, 100))
    f.left([0, 25, 50, 75, 100], "percent", grid=True)
    c.segment(f.at(0, 0), f.at(4, 0), width=0.8)
    for k, (name, three) in enumerate(FOUR.items()):
        for j, v in enumerate(three):
            x = f.at(k + 0.14 + 0.25 * j, 0)[0]
            h = f.at(0, v)[1] - f.y[0]
            if j == 0:
                c.polygon([(x, f.y[0]), (x + 0.6, f.y[0]), (x + 0.6, f.y[0] + h), (x, f.y[0] + h)], fill="white", color="ink", width=1.0)
            else:
                bar(c, x, f.y[0], 0.6, h, MASS if j == 1 else GONE, hatch=j == 2)
            words(c, x + 0.3, f.y[0] + h + 0.22, str(v), size="small")
        words(c, f.at(k + 0.5, 0)[0], f.y[0] - 0.35, name)
    words(c, 1.4, 0.85, "white: yield, blue-grey: atom economy, hatched: reaction mass efficiency", pos="right", colour="mutedtext")
    says(c, 13.2, 0.35, "invented")

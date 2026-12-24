"""B1, Chapter 8, fig:mmk-first-guess. The five starting rates and a guess by hand: 0.8 for the flat end, half of it at about 17."""

from _b1 import PROTEIN, page
from _b1_03 import graph
from _b1_08 import dot, law, line, plain, say
from chb.figlib import FULL, figure

RATES = ((20.8, 0.45), (41.6, 0.52), (83.0, 0.68), (166.7, 0.69), (333.0, 0.75))          # mmol/L, mmol/(L min), of B1 Chapter 7
TOP, HALF = 0.8, 17.0


@figure("b1-08-first-guess", size=(FULL, 2.9), kind="graph",
        alt="Five dots of the starting rate against the sucrose, with a curve drawn through them. A dashed line at 0.8 is the guessed end. From half of it, 0.4, a line goes right to the "
            "curve and down to about 17 millimoles per litre.")
def draw(c):
    page(c, FULL, 2.9)
    at = graph(c, 1.3, 1.35, 11.4, 5.15, (0, 350), (0, 0.9), range(0, 351, 50), (0, 0.2, 0.4, 0.6, 0.8), "sucrose at the start, in mmol/L", "starting rate, in mmol/(L min)", fx=plain, fy=plain)
    c.segment(at(0, TOP), at(350, TOP), width=1.1, dash="dashed")
    line(c, at, lambda s: law(s, HALF, TOP), 0, 350, PROTEIN, 1.8, power=2)
    c.path([at(0, TOP / 2), at(HALF, TOP / 2)], width=1.2)
    c.arrow(at(HALF, TOP / 2), at(HALF, 0), width=1.2)
    for p in RATES:
        assert abs(p[1] - law(p[0], HALF, TOP)) < 0.06
        dot(c, at(*p), "ink", 0.12)
    say(c, at(200, TOP), "1. guess the flat end", "above", gap=2)
    say(c, at(23, 0.33), "2. go to half of it", gap=2)
    say(c, at(23, 0.08), "3. read the substrate: 15 to 20", gap=2)

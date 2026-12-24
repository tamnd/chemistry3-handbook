"""T1, Chapter 10, Section 3. Three tanks: in and out against the level. Where does a level stop that starts at 40 cm?"""

from _t1_10 import FULL, GREY, IN, OUT, WATER, dot, figure, math, page, plot, poly, words

H = 2.65
ROOT = [(60 * (i / 60) ** 2, i / 60) for i in range(61)]                      # the level and a root that is 1 at the rim
CASES = (([(0, 5), (60, 5)], 5 / math.sqrt(25 / 60)), ([(0, 8), (60, 8)], 6.5), ([(0, 9), (30, 9), (60, 4.5)], 6 / math.sqrt(50 / 60)))
assert abs(CASES[0][1] * math.sqrt(25 / 60) - 5) < 1e-9 and abs(CASES[2][1] * math.sqrt(50 / 60) - 6) < 1e-9        # they cross at 25 and at 50 cm


@figure("t1-10-check-where-it-stops", size=(FULL, H), kind="graph",
        alt="Three graphs of flow against level from 0 to the rim at 60 centimetres, each with a dot at 40 centimetres on the axis. In 1 the flat inflow and the rising outflow cross at 25 centimetres. In 2 the flat inflow lies above the outflow at every level. In 3 the inflow is flat up to 30 centimetres and then falls, and it crosses the outflow at 50 centimetres.")
def way(c):
    page(c, FULL, H)
    for k, (ins, a) in enumerate(CASES):
        x0 = 0.5 + 4.45 * k
        at = plot(c, (x0, 1.1, x0 + 3.5, 4.9), (0, 60), (0, 10), (0, 20, 40, 60), (), "Level, cm", "Flow")
        words(c, x0 + 3.2, 5.45, str(k + 1), size="large")
        poly(c, at, ins, IN)
        poly(c, at, [(h, a * r) for h, r in ROOT], OUT, dash="dashed")
        c.segment(at(60, 0), at(60, 9.6), color=GREY, width=1.6)
        dot(c, at(40, 0), WATER, 0.12)
        words(c, at(9, 0)[0], at(0, ins[0][1] + 0.75)[1], "in", colour=IN)
        words(c, at(15, 0)[0], at(0, a * math.sqrt(0.25) - 1.1)[1], "out", colour=OUT)
        if k == 0:
            words(c, at(58, 0)[0], at(0, 9.1)[1], "the rim", pos="left", colour=GREY)

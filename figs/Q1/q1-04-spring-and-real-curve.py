"""Q1, Chapter 4, fig:vib-spring-and-real-curve. The curve of H2 from data/P1/pachucki-2010, the parabola with the same bend, and the Morse formula."""

from _q1_04 import GREY, INK, KINETIC, MOLE, MOST, NA, POTENTIAL, TOTAL, frame, math, np, page, stiff, text
from _q1_04h2 import BEST, DEEP, valley

from chb.figlib import figure

H = 3.2
K, D = stiff("H2"), DEEP * MOLE
bend = lambda x: K * ((x - BEST) * 1e-12) ** 2 / 2 * NA / 1000
A = math.sqrt(K * 1e-24 * NA / 1000 / (2 * D))                    # per pm
morse = lambda x: D * (1 - math.exp(-A * (x - BEST))) ** 2
_e = 0.05
_real = (valley(BEST + _e) - 2 * valley(BEST) + valley(BEST - _e)) / _e ** 2 * MOLE
assert abs(_real / (K * 1e-24 * NA / 1000) - 1) < 0.02 and round(D) == 458


@figure("q1-04-spring-and-real-curve", size=(MOST, H), kind="graph",
        alt="Energy against distance from 30 to 300 picometres. The calculated curve has its floor at 74 and then goes up to a flat end at 458 kilojoules per mole. The dashed parabola fits it at the floor only and leaves the picture "
            "at 115 to 120 picometres. The dotted Morse curve stays close to the calculated one.")
def curves(c):
    page(c, MOST, H)
    f = frame(c, (30, 300), (0, 600), (1.25, 0.95, 10.8, 7.1))
    f.axes("R", r"\mathrm{energy}", r"\mathrm{pm}", r"\mathrm{kJ/mol}", xticks=(50, 100, 150, 200, 250, 300), yticks=(0, 100, 200, 300, 400, 500, 600), over=(0.15, 0.25))
    xs = np.linspace(34, 300, 500)
    c.path([f(x, y) for x, y in zip(xs, valley(xs) * MOLE) if y <= 600], color=TOTAL, width=2.1)
    c.path([f(x, bend(x)) for x in xs if bend(x) <= 600], color=POTENTIAL, width=1.6, dash="dashed")
    c.path([f(x, morse(x)) for x in xs if morse(x) <= 600], color=KINETIC, width=1.8, dash="dotted")
    c.segment(f(130, D), f(300, D), color=GREY, width=0.6)
    text(c, *f(250, D), "458, two free atoms", INK, "above", gap=3)
    text(c, *f(134, 545), "parabola", POTENTIAL, "right", gap=4)
    text(c, *f(182, 270), "calculated curve", TOTAL, "right", gap=0)
    c.segment(f(180, 270), f(147, float(valley(147)) * MOLE), color=TOTAL, width=0.5)
    text(c, *f(182, 170), "Morse", KINETIC, "right", gap=0)
    c.segment(f(180, 170), f(124, morse(124)), color=KINETIC, width=0.5)

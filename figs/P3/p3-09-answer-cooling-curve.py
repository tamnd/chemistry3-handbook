"""P3, Chapter 9, fig:ice-answer-cooling. The two curves of cooling for one mole of water."""

from _p3_09 import HEAT, WORK, draw, graph, ice_vapour, page, words

from chb.figlib import WIDE, figure


@figure("p3-09-answer-cooling-curve", size=(WIDE, 3.1), aspect="auto", kind="graph",
        alt="Temperature against lost heat. Curve A falls to 100 degrees, stays level for 40.65 kilojoules, falls to 0 degrees, stays level for 6.01 kilojoules and falls to minus 20. Curve B falls quickly to minus 8 degrees, stays level for 51 kilojoules, and falls to minus 20.")
def curves(c):
    page(c, WIDE, 3.1)
    f = graph(c, (0, 60), (-20, 120), (1.2, 1.15, 10.3, 7.0), (0, 10, 20, 30, 40, 50, 60), (-20, 0, 20, 40, 60, 80, 100, 120), "lost heat in kJ/mol", "temperature in °C", left=1.05)
    x, A = 0.0, [(0.0, 120)]
    for q, t in ((0.74, 100), (40.65, 100), (7.53, 0), (6.01, 0), (0.75, -20)):
        x += q
        A.append((x, t))
    assert round(x, 1) == 55.7
    ts = min(range(-120, -40), key=lambda k: abs(ice_vapour(273.15 + k / 10) - 300)) / 10
    assert -9 < ts < -8, ts
    B = [(0, 120), (0.037 * (120 - ts), ts), (0.037 * (120 - ts) + 51.1, ts), (0.037 * (120 - ts) + 51.1 + 0.0376 * (20 + ts), -20)]
    draw(c, f, A, HEAT, 2.6)
    draw(c, f, B, WORK, 2.4, "dashed")
    words(c, *f(21, 108), "A: boiling line, 40.65 kJ/mol", HEAT)
    words(c, *f(46.5, 60), "A", HEAT, pos="right")
    words(c, *f(52.4, 11), "6.01", HEAT)
    words(c, *f(24, 1.5), "B: steam to ice, 51 kJ/mol", WORK)

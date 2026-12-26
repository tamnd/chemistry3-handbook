"""P5, Chapter 12, fig:ftr-way-lines. One tooth and its twin for four ways of the mirror."""

from _p5_10 import FULL, GREY, SHAKE, Graph, figure, page, say, says
from _p5_12 import ALL, STEP, absorbance, cut, light, signal

H = 2.9
GAS, EMPTY = signal(light(True)), signal(light(False))
WAYS = ((ALL, "4.15 cm", 0.42), (ALL // 2, "2.07 cm", 0.24), (ALL // 4, "1.04 cm", 0.13), (ALL // 8, "0.52 cm", 0.066))


@figure("p5-12-way-makes-the-lines", size=(FULL, H), kind="graph",
        alt="Four pictures side by side, each with the wavenumber from 2921 to 2929. With 4.15 centimetres there are two thin lines with the heights 0.42 and 0.15. With 2.07 the heights are 0.24 and 0.09, and the lines are wider. With 1.04 there are two low hills that touch. With 0.52 there is one flat hill.")
def draw(c):
    page(c, FULL, H)
    for k, (n, words, top) in enumerate(WAYS):
        x0 = 1.15 + 3.08 * k
        nu, a = absorbance(n, zeros=8 * ALL // n if n < ALL else 8, with_gas=GAS, empty=EMPTY)
        p = cut(nu, a, 2921, 2929)[::4]
        assert abs(max(y for _, y in p) - top) < 0.006, (n, max(y for _, y in p))
        g = Graph(c, (x0, 1.1, x0 + 2.85, 5.9), (2921, 2929), (0, 0.45))
        g.area(p, SHAKE, 0.75)
        g.line(p, SHAKE, 1.5)
        g.frame([(v, f"{v:g}" if k == 0 else "") for v in (0, 0.1, 0.2, 0.3, 0.4)], [(2923, "2923"), (2927, "2927")])
        say(c, x0 + 1.42, 6.75, words)
        say(c, x0 + 1.42, 6.3, f"{n:,} readings", color=GREY)
        assert abs(n * STEP - float(words[:4])) < 0.006
    g.names("wavenumber, cm⁻¹")
    say(c, 0.1, 6.75, "way:", pos="right")
    say(c, 0.1, 0.32, "absorbance", pos="right", color=GREY)
    says(c, 5.0, 0.32, "calculated")

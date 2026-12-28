"""Q2, Chapter 1, fig:pln-error-factor. The factor in a constant against the error in the Gibbs energy, on a scale of tens."""
from _q2_01 import FORCE, FULL, HYBRID, MEASURED, RT, figure, frame, lines, math, page


@figure("q2-01-error-becomes-a-factor", size=(FULL, 2.9), kind="graph",
        alt="A graph with the error in kilojoules per mole from 0 to 20 and the factor in the constant from 1 to 10,000 in steps of ten. A straight blue line rises from 1. Marked points: 1 gives 1.5, 4 gives 5.0, 5.7 gives 10, 10 gives 56, 20 gives 3,200. "
            "A step under the line shows that each 5.7 kilojoules cost a factor of ten.")
def factor(c):
    page(c, FULL, 2.9)
    f = frame(c, (0, 20), (0, 4), (1.7, 1.2, 12.6, 6.55))
    f.axes("", "", xticks=range(0, 21, 5), yticks=range(5), yticklabels=["1", "10", "100", "1000", "10 000"], grid=True, over=0.2)
    c.text(f(10, 0) - (0, 0.85), "error of the Gibbs energy in kJ/mol")
    c.text((0.35, 7.05), "factor in the constant at 25 °C", pos="right", gap=0)
    f.curve(lambda x: x / RT / math.log(10), 0, 20, color=HYBRID, width=2.0)
    for x, words, pos in ((1, "1.5", "above left"), (4, "5.0", "below right"), (10, "56", "below right"), (20, "3200", "above left")):
        v = math.exp(x / RT)
        assert f"{v:.2g}" == str(float(words)).rstrip("0").rstrip(".") or round(v, 1) == float(words) or round(v, -2) == float(words)
        f.point(x, math.log10(v), words, color=MEASURED, pos=pos)
    d = RT * math.log(10)
    assert round(d, 2) == 5.71
    a = f(10, 10 / d)
    b = f(10 + d, 10 / d)
    top = f(10 + d, 10 / d + 1)
    c.path([a, b, top], color=FORCE, width=1.5)
    c.text((a + b) / 2 - (0, 0.05), "5.7 kJ/mol", pos="below", color=FORCE)
    lines(c, *(b + (0.15, 0.68)), "ten times", pos="right", color=FORCE)

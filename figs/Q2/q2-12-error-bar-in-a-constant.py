"""Q2, Chapter 12, fig:err-constant-bar. The error of a Gibbs energy as a factor in a constant at 298 K."""
from _q2_12 import FULL, HYBRID, INK, STRUT, figure, frame, lines, math, np, num, page


@figure("q2-12-error-bar-in-a-constant", size=(FULL, 2.9), kind="graph",
        alt="A straight line on a scale with powers of ten: factor 1 at 0, factor 10 at 5.7 kJ/mol, factor 100 at 11.4. Three points: 1.1 kJ/mol gives 1.6, 4.2 gives 5.4, 6.7 gives 15.")
def chart(c):
    page(c, FULL, 2.9)
    rt = 2.479
    f = frame(c, (0, 12), (0, 2.1), (1.5, 1.35, 13.0, 6.7))
    f.axes("", "", xticks=range(0, 13, 2), yticks=(0, 1, 2), yticklabels=["1", "10", "100"], grid=True, over=0)
    c.path([f(0, 0), f(12, 12 / rt / math.log(10))], color=HYBRID, width=2.0)
    for g, fac, words in ((1.1, "1.6", "bar for an alcohol"), (4.184, "5.4", "“chemical accuracy”, 1 kcal/mol"), (6.7, "15", "error for ethanol, nothing taken off")):
        v = math.exp(g / rt)
        assert float(f"{v:.2g}") == float(fac), v
        c.point(f(g, math.log10(v)), color=INK, r=2.8)
        c.text(f(g + 0.25, math.log10(v) - 0.08), STRUT + f"{num(g, 1)}: factor {fac}, {words}", pos="right", gap=0, size="footnotesize")
    lines(c, 7.2, 0.4, "error of the Gibbs energy, kJ/mol")
    lines(c, 0.3, 7.05, "factor in the constant at 298 K", pos="right", color="muted", size="footnotesize")

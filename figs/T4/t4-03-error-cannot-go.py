"""T4, Chapter 3, misconceptions. The wrong idea at 25 °C beside the curve up to 1000 °C."""

from _t4_03 import FULL, REFORM, WRONG, curve, figure, mark, page, plot, reformer, says, words

H = 2.7


@figure("t4-03-error-cannot-go", size=(FULL, H), kind="graph",
        alt="A graph of the share of methane that reacts with steam at 1 bar against the temperature from 25 to 1000 degrees Celsius. A dashed flat line at zero shows the wrong idea: it does not go at 25 degrees, so it never goes. The true curve is zero up to about 200 degrees, reaches one half near 515 degrees and nearly one hundred percent at 800 degrees.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.3, 1.2, 9.6, 5.8), (0, 1000), (0, 100), (0, 200, 400, 600, 800, 1000), (0, 20, 40, 60, 80, 100), "temperature, °C", "methane that reacts, percent", grid=True)
    assert 0.48 < reformer(515, 1, 3)[0] < 0.52
    curve(c, at, lambda t: 100 * reformer(t, 1, 3)[0] if t > 150 else 0, 25, 1000, REFORM, width=2.0, n=100)
    curve(c, at, lambda t: 1.2, 25, 1000, WRONG, width=1.4, dash="dashed", n=2)
    mark(c, *at(25, 0), REFORM)
    words(c, 9.75, at(0, 100)[1], "what the table says", pos="right", colour=REFORM)
    words(c, 9.75, at(0, 14)[1], ["\\textquotedblleft not at 25 °C,", "so never\\textquotedblright"], pos="right", colour=WRONG)
    says(c, 13.3, 6.35, "model: equilibrium at 1 bar, three of steam")

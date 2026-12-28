"""T3, Chapter 7, fig:cgr-cgr-where-the-mass-goes. One kilogram of glucose on its way to four products. The moving figure is interactive/cgr-where-the-mass-goes."""

from _t3 import GONE, MARK, MASS, WATER, page, says, words
from _t3_03 import bar
from _t3_07 import best

from chb.figlib import FULL, figure


@figure("t3-07-cgr-where-the-mass-goes", size=(FULL, 3.0), kind="drawing",
        alt="Four bars of the same length, each 1 kg of glucose. Polylactide keeps 800 g and 200 g leave as water. HMF keeps 700 g "
            "and 300 g leave as water. Ethanol keeps 511 g and 489 g leave as carbon dioxide. Ethene keeps 311 g, 489 g leave as "
            "carbon dioxide and 200 g as water.")
def views(c):
    page(c, FULL, 3.0)
    X0, L = 3.0, 10.0
    words(c, X0, 7.05, "1 kg of glucose", pos="right")
    for k, name in enumerate(("polylactide", "HMF", "ethanol", "ethene")):
        y = 5.6 - 1.4 * k
        p, g, w = best(name)
        words(c, X0 - 0.2, y + 0.4, name, pos="left")
        bar(c, X0, y, L * p / 100, 0.8, MASS)
        bar(c, X0 + L * p / 100, y, L * g / 100, 0.8, GONE, hatch=True)
        bar(c, X0 + L * (p + g) / 100, y, L * w / 100, 0.8, WATER)
        for a, v, t in ((0, p, ""), (p, g, "CO₂ "), (p + g, w, "water ")):
            if v:
                x = X0 + L * (a + v / 2) / 100
                if t.startswith("CO"):
                    c.polygon([(x - 0.75, y + 0.18), (x + 0.75, y + 0.18), (x + 0.75, y + 0.62), (x - 0.75, y + 0.62)], fill="white", color=None, layer=MARK)
                words(c, x, y + 0.4, f"{t}{10 * v:.0f} g")
    says(c, 13.0, 0.6, "computed from the formulas")

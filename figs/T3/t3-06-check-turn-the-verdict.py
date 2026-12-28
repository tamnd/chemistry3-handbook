"""T3, Chapter 6, fig:nrj-check-turn-the-verdict. A cold way as a curve and a hot way as a level line."""

from _t3 import ENERGY, WATER, page, words
from _t3_06 import STEAM, dry, graph, stir, warm
from chb.figlib import FULL, figure


@figure("t3-06-check-turn-the-verdict", size=(FULL, 3.0), kind="graph",
        alt="A falling full curve for a cold way against the strength from 5 to 20 percent. A level broken line stands at 27.5 "
            "megajoules, the hot way at 10 percent. The curve crosses the line a little below 10 percent. The crossing is not "
            "marked.")
def views(c):
    page(c, FULL, 3.0)
    def cold(w):
        return dry(w) + stir(72, w)

    line = dry(0.1) + warm(100, 0.1)
    if round(line, 1) != 27.5 or round((stir(72, 1) + STEAM) / (line + STEAM), 3) != 0.095:
        raise ValueError("the tie of the question")
    f = graph(c, (1.5, 1.35, 13.0, 6.4), (0, 20), (0, 60), range(0, 21, 2), range(0, 61, 10), "product in the mixture, percent", "energy for 1 kg of dry product, MJ")
    ws = [0.0456 + 0.1544 * (i / 200) ** 1.5 for i in range(201)]
    f.curve(([100 * w for w in ws], [cold(w) for w in ws]), color=WATER, width=1.9)
    f.curve(((0, 20), (line, line)), color=ENERGY, width=1.6, dash="dashed")
    x, y = f(12.4, 32)
    words(c, x, y, "hot way, at 10 percent", pos="right", colour=ENERGY)
    x, y = f(6.6, 46)
    words(c, x, y, "cold way, 72 hours of stirring", pos="right", colour=WATER)

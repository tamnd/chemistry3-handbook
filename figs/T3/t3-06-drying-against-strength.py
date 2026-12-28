"""T3, Chapter 6, fig:nrj-drying-against-strength. The heat for drying against the strength of the mixture."""

from _t3 import ENERGY, MARK, page, words
from _t3_06 import dry, graph
from chb.figlib import FULL, figure


@figure("t3-06-drying-against-strength", size=(FULL, 3.0), kind="graph",
        alt="A falling curve. To the right the strength of the mixture from 0 to 50 percent, upwards the heat from 0 to 140 "
            "megajoules. Marked points: 127 at 2 percent, 49 at 5, 23.3 at 10, 10.4 at 20 and 2.6 at 50.")
def views(c):
    page(c, FULL, 3.0)
    f = graph(c, (1.6, 1.35, 13.0, 6.4), (0, 50), (0, 140), range(0, 51, 10), range(0, 141, 20), "product in the mixture, percent", "heat for 1 kg of dry product, MJ")
    ws = [1.83 + 0.2 * i for i in range(241)] + [50]
    f.curve((ws, [dry(w / 100) for w in ws]), color=ENERGY, width=2.0)
    for w, t in ((2, "127"), (5, "49"), (10, "23.3"), (20, "10.4"), (50, "2.6")):
        x, y = f(w, dry(w / 100))
        c.circle((x, y), 0.08, fill=ENERGY, color=ENERGY, layer=MARK)
        words(c, x + (0.12 if w < 50 else -0.1), y + (0.12 if w < 10 else 0.33), t, pos="right" if w < 50 else "left")

"""T3, Chapter 6, fig:nrj-cold-or-hot. The two ways against the strength of the mixture."""

from _t3 import ENERGY, GREY, MARK, WATER, page, words
from _t3_06 import TIE, dry, graph, stir, warm
from chb.figlib import FULL, figure


@figure("t3-06-nrj-cold-or-hot", size=(FULL, 3.1), kind="graph",
        alt="Two falling curves close together. To the right the strength from 5 to 50 percent, upwards the energy from 0 to 60 "
            "megajoules. The full line is the cold way with 48 hours of stirring, the broken line above it is the hot way with 130 "
            "degrees of warming. A level line at 13.1 megajoules joins the cold way at 17.6 percent and the hot way at 20 percent.")
def views(c):
    page(c, FULL, 3.1)
    f = graph(c, (1.5, 1.35, 13.0, 6.6), (0, 50), (0, 60), range(0, 51, 10), range(0, 61, 10), "product in the mixture, percent", "energy for 1 kg of dry product, MJ")
    def cold(w):
        return dry(w) + stir(48, w)

    def hot(w):
        return dry(w) + warm(130, w) + stir(0.5, w)

    for g, ink, dash in ((cold, WATER, "solid"), (hot, ENERGY, "dashed")):
        w0 = 0.0442 if g is cold else 0.0502
        ws = [w0 + (0.5 - w0) * (i / 200) ** 2 for i in range(201)]
        f.curve(([100 * w for w in ws], [g(w) for w in ws]), color=ink, width=1.9, dash=dash)
    f.curve(((0, 20), (hot(0.2), hot(0.2))), color=GREY, width=0.8, dash="dotted")
    for w, ink in ((TIE, WATER), (0.2, ENERGY)):
        x, y = f(100 * w, hot(0.2))
        c.circle((x, y), 0.08, fill=ink, color=ink, layer=MARK)
    x, y = f(21.5, 17.5)
    words(c, x, y, "17.6 percent cold or 20 hot: 13.1 MJ", pos="right")
    x, y = f(17, 44)
    words(c, x, y, ["hot: 130 degrees of warming,", "half an hour of stirring"], pos="right", colour=ENERGY)
    x, y = f(17, 31)
    words(c, x, y, "cold: 48 hours of stirring", pos="right", colour=WATER)

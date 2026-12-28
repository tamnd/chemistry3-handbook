"""T4, Chapter 2, fig:fed-seven-carriers. The tonnes of the seven carriers in 2020, with two uses of each."""

from _t4_02 import FULL, MASS, WORLD20, figure, page, rect, words

USES = {"ammonia": "fertilizer, nylon", "ethene": "film and bottles, antifreeze", "propene": "food tubs, ropes", "methanol": "glue for boards, fuel", "xylenes": "drink bottles, polyester cloth",
        "benzene": "foam cups, nylon", "toluene": "soft foam, solvents"}


@figure("t4-02-seven-carriers", size=(FULL, 2.95), kind="graph",
        alt="Seven bars in million tonnes for 2020: ammonia 185, ethene 162, propene 113, methanol 102, xylenes 46, benzene 42, toluene 27. Beside each bar stand two uses, for example food tubs and ropes for "
            "propene.")
def views(c):
    page(c, FULL, 2.95)
    k = 5.4 / 185
    words(c, 2.4, 6.95, "million tonnes in 2020", pos="right")
    words(c, 9.4, 6.95, "two uses", pos="right")
    for i, (name, m) in enumerate(WORLD20.items()):
        y = 6.2 - 0.9 * i
        words(c, 2.2, y, name, pos="left")
        rect(c, 2.4, y - 0.27, 2.4 + k * m, y + 0.27, colour=MASS, fill=MASS, k=0.45 if name in ("ammonia", "methanol") else 0.65)
        words(c, 2.55 + k * m, y, f"{m:.0f}", pos="right")
        words(c, 9.4, y, USES[name], pos="right")
    c.segment((2.4, 0.35), (2.4, 6.6), color="ink", width=1.0)

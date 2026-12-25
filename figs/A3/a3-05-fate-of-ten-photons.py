"""A3, Chapter 5, fig:glw-fate. Ten photons into a cup, with a quantum yield of 0.5."""

from _a3_05 import BACK, FULL, GLASS, GLOW, HEAT, IN, cos, molecule, page, photon, pi, rect, sin, words

from chb.figlib import figure


@figure("a3-05-fate-of-ten-photons", size=(FULL, 2.9), kind="particles",
        alt="Ten violet wavy arrows go into a cup with ten molecules, each of two flat rings. Five molecules are bright, and "
            "from each a blue wavy arrow leaves in a direction of its own. The other five molecules are pale, and short red "
            "lines beside them stand for heat.")
def fig(c):
    page(c, FULL, 2.9)
    rect(c, 4.0, 0.8, 10.4, 6.6, color=GLASS, fill="#CFE8F7", k=0.85, width=1.6, layer=BACK)
    ways = {0: 100, 2: 35, 5: -110, 6: 62, 9: -75}
    for i in range(10):
        x, y = 5.0 + 1.1 * (i % 5) + (0.0 if i < 5 else 0.35), (5.2 if i < 5 else 2.3) + 0.55 * ((i * 3) % 4 - 1.5)
        molecule(c, x, y, 0.2, bright=i in ways)
        if i in ways:
            a = ways[i] * pi / 180
            photon(c, (x + 0.45 * cos(a), y + 0.45 * sin(a)), (x + 1.75 * cos(a), y + 1.75 * sin(a)), color=GLOW, wave=0.36, high=0.08)
        else:
            for s in (-0.3, 0, 0.3):
                c.path([(x + s + 0.05 * sin(t), y - 0.28 - 0.06 * t) for t in range(7)], color=HEAT, width=0.9)
    for i in range(10):
        photon(c, (0.5 + 0.35 * (i % 2), 1.15 + 0.55 * i), (3.8, 1.15 + 0.55 * i), wave=0.26, high=0.07, width=0.9)
    words(c, 2.1, 0.55, "ten in", color=IN)
    words(c, 10.7, 5.6, "five come out", "as light", pos="right", color=GLOW)
    words(c, 10.7, 2.3, "five become", "heat", pos="right", color=HEAT)

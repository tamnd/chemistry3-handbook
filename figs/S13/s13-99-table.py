"""S13, Tables, fig:s13-thirty-six. The elements 1 to 36 with the proton number, the relative atomic mass and the shells."""

from _s13 import page, tile
from _s13_00 import rings, weight
from _s13_08_table import CLASSES, HYDROGEN, METAL, NONMETAL
from _s13_cards import CARDS
from chb.figlib import FULL, elements, figure

H = 3.6
MAIN = {1: 0, 2: 1, 13: 2, 14: 3, 15: 4, 16: 5, 17: 6, 18: 7}


def put(c, x, y, s, w, h):
    e = elements.element(s)
    kind = None if CLASSES[s] == HYDROGEN else {METAL: "metal", NONMETAL: "nonmetal"}.get(CLASSES[s], "between")
    tile(c, x, y, r"\ ", kind, w=w, h=h)
    c.label((x + w / 2, y + 0.61 * h), rf"\smash{{\mathrm{{{s}}}}}\vphantom{{\mathrm{{H}}}}", pos="center", size="large")
    c.label((x + 0.08, y + h - 0.3), str(e.number), pos="right", size="footnotesize", gap=0, tick=True)
    c.label((x + w / 2, y + 0.31 * h), weight(s), pos="center", size="footnotesize", tick=True)
    c.label((x + w / 2, y + 0.12 * h), ", ".join(map(str, rings(s))), pos="center", size="footnotesize", tick=True)


@figure("s13-99-table", size=(FULL, H), aspect="auto", kind="map",
        alt="The first 36 elements as cells with the proton number, the symbol, the relative atomic mass and the shells. The first two and the last six groups "
            "stand in eight columns. The ten elements from scandium to zinc stand in a strip of their own below.")
def table(c):
    page(c, FULL, H)
    w, h = 1.62, 1.55
    for s in elements.SYMBOLS:
        e = elements.element(s)
        if e.number > 36:
            continue
        if 21 <= e.number <= 30:
            put(c, 0.12 + 1.325 * (e.number - 21), 0.1, s, 1.28, h)
        else:
            put(c, 0.12 + 1.67 * MAIN[CARDS[s].group], 9.05 - 1.62 - 1.72 * (CARDS[s].period - 1), s, w, h)

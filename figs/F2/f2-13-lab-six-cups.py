"""F2, Chapter 13, fig:was-lab-six-cups. The home lab: a tenth goes from cup to cup, and at the end all cups meet in one bowl beside a bowl with one drop."""

from _f2_01 import bend
from _f2_13 import GOOD, STEEL, WATER, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
RED = "#C0204A"
TINTS = (0.25, 0.78, 0.95, 0.985, None, None)
STAY = ("0.9", "0.09", "0.009", "0.0009", "0.00009", "0.00001")
WATERS = (200, 180, 180, 180, 180, 180)
assert sum(WATERS) == 1100


def cup(c, x, y, k, w=1.0, h=1.25, level=0.62):
    def half(z):
        return w * (0.4 + 0.1 * z)
    c.polygon([(x - half(0), y), (x + half(0), y), (x + half(level), y + level * h), (x - half(level), y + level * h)], fill=tint(RED, k) if k else tint(WATER, 0.9), color=None)
    c.path([(x - half(1), y + h), (x - half(0), y), (x + half(0), y), (x + half(1), y + h)], width=1.1)


def bowl(c, x, y, k, w=2.3, h=1.1, level=0.7):
    def half(z):
        return w * (0.32 + 0.18 * z)
    c.polygon([(x - half(0), y), (x + half(0), y), (x + half(level), y + level * h), (x - half(level), y + level * h)], fill=tint(RED, k), color=None)
    c.path([(x - half(1) - 0.12, y + h), (x - half(1), y + h), (x - half(0), y), (x + half(0), y), (x + half(1), y + h), (x + half(1) + 0.12, y + h)], width=1.1)


@figure("f2-13-lab-six-cups", size=(FULL, 3.0), kind="drawing",
        alt="Six cups in a row. An arrow with 20 grams goes from each cup to the next. The first cup is strongly red, the second pale, the third hardly coloured, and the others look like water. Below stand the shares "
            "that stay: 0.9, 0.09, 0.009 and so on to 0.00001. The second cup stands on a scale that shows 20 grams. In the lower row are two bowls with the same pale red: all six cups together, and 1100 grams of water with one drop.")
def six_cups(c):
    c.view(0, 13.4, 0, 6.55)
    for i in range(6):
        x = 2.35 + 1.95 * i
        cup(c, x, 4.15, TINTS[i])
        words(c, x, 3.3 if i == 1 else 3.85, "20 g" if i == 1 else f"cup {i + 1}", size="scriptsize")
        words(c, x, 2.7, STAY[i], color=RED if i < 3 else "ink", size="scriptsize")
        if i < 5:
            bend(c, (x + 0.3, 5.5), (x + 1.65, 5.5), 0.35, STEEL, 1.1)
            words(c, x + 0.98, 6.15, "20 g", color=STEEL, size="scriptsize")
    c.rounded_rect(3.6, 3.98, 5.0, 4.12, 0.04, fill=STEEL, color=None)
    c.rounded_rect(3.7, 3.05, 4.9, 3.95, 0.06, color=STEEL, width=1.1)
    words(c, 4.3, 3.7, "cup 2", size="scriptsize", color="muted")
    words(c, 0.1, 2.7, "stays", pos="right", size="scriptsize", color="muted")
    c.segment((0.1, 2.3), (13.3, 2.3), color="light", width=0.8)
    # one drop in 1100 g is 5.5 times paler than one drop in 200 g
    for x, name in ((4.0, ["all six cups", "together"]), (9.0, ["1100 g of water", "and one drop"])):
        bowl(c, x, 0.55, 0.68)
        words(c, x + 1.45, 1.2, name, pos="right", size="scriptsize", color=GOOD)
    words(c, 4.0, 0.25, "all", size="scriptsize")
    words(c, 9.0, 0.25, "straight", size="scriptsize")

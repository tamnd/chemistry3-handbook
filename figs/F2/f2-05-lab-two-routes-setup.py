"""F2, Chapter 5, fig:mak-lab-routes. The home lab: four drops in 2000 g of water, or forty drops in 400 g and a tenth of that in 2000 g."""

from _f2_05 import PUSH, STEEL, WATER, falling, scale, tint

from chb.figlib import FULL, figure

BLUE = "#1F5FA8"
STOCK, WEAK = tint(BLUE, 0.15), tint(BLUE, 0.72)
assert 40 * 40 / 400 == 4


def bottle(c, x, y):
    """A small bottle of food colour on its head, with its tip at (x, y)."""
    c.path([(x - 0.12, y), (x + 0.12, y), (x + 0.4, y + 1.0), (x + 1.0, y + 1.3), (x + 1.0, y + 4.0), (x - 1.0, y + 4.0), (x - 1.0, y + 1.3), (x - 0.4, y + 1.0)], closed=True,
           fill=tint(BLUE, 0.25), width=0.9)


def bowl(c, x, y, level=0.62, fill=WEAK, w=9.0, h=4.6):
    def half(z):
        return w * (0.34 + 0.16 * z)
    c.path([(x - half(0), y), (x + half(0), y), (x + half(level), y + level * h), (x - half(level), y + level * h)], closed=True, fill=fill, color=None)
    c.segment((x - half(level), y + level * h), (x + half(level), y + level * h), color=WATER, width=0.8)
    c.path([(x - half(1) - 0.4, y + h), (x - half(1), y + h), (x - half(0), y), (x + half(0), y), (x + half(1), y + h), (x + half(1) + 0.4, y + h)], width=1.1)


def pot(c, x, y, level=0.55, fill=STOCK, w=5.0, h=5.4):
    c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + level * h), (x - w / 2, y + level * h)], closed=True, fill=fill, color=None)
    c.path([(x - w / 2 - 0.5, y + h), (x - w / 2, y + 0.9 * h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], width=1.1)
    c.path([(x + w / 2, y + 0.85 * h), (x + w / 2 + 1.5, y + 0.8 * h), (x + w / 2 + 1.4, y + 0.3 * h), (x + w / 2, y + 0.2 * h)], width=1.5, color=STEEL, smooth=True)


@figure("f2-05-lab-two-routes-setup", size=(FULL, 3.6), kind="apparatus",
        alt="Two rows. Upper row, route 1: a bottle lets four drops fall into a bowl on a scale that shows 2000 grams, and the water is pale blue. Lower row, route 2: forty drops fall into "
            "a jug on a scale that shows 400 grams, and the water is dark blue. An arrow with 40 grams leads to a bowl on a scale that shows 2000 grams, with the same pale blue.")
def routes(c):
    c.view(-6.5, 35.5, -1.6, 27.6)
    for base, name in ((14.8, "route 1"), (0.0, "route 2")):
        c.segment((-6.5, base), (35.5, base), color="muted", width=0.9)
        c.text((-6.3, base + 10.6), name, pos="right", gap=0, size="normalsize", color=PUSH)
    top = scale(c, 27.0, 14.8, "2000 g", w=9.6, h=2.0)
    bowl(c, 27.0, top)
    bottle(c, 27.0, top + 6.2)
    falling(c, (27.0, top + 5.2), r=0.26, fill=BLUE)
    c.text((28.6, top + 7.4), "4 drops", pos="right", gap=0)
    c.text((21.6, top + 2.0), "bowl 1", pos="left", gap=0)
    top = scale(c, 5.0, 0.0, "400 g", w=8.4, h=2.0)
    pot(c, 5.0, top)
    bottle(c, 5.0, top + 6.6)
    falling(c, (5.0, top + 5.6), r=0.26, fill=BLUE)
    c.text((6.6, top + 7.8), "40 drops", pos="right", gap=0)
    c.text((1.6, top + 1.6), "strong", pos="left", gap=0)
    top = scale(c, 27.0, 0.0, "2000 g", w=9.6, h=2.0)
    bowl(c, 27.0, top)
    c.path([(10.0, top + 4.6), (14.0, top + 6.6), (19.0, top + 6.8), (24.6, top + 5.4)], color=PUSH, width=1.4, arrow="->", smooth=True)
    c.text((16.6, top + 7.1), "40 g of it", pos="above", gap=0, color=PUSH)
    c.text((21.6, top + 2.0), "bowl 2", pos="left", gap=0)
    c.text((16.6, -0.5), "water comes in until the scale shows the number", pos="below", gap=0, color="muted", size="footnotesize")

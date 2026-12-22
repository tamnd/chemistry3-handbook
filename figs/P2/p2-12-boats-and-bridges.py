"""P2, Chapter 12, fig:cor-boats-and-bridges. The joint in the Statue of Liberty: as built, and a century later."""

from _p2_12 import COPPER, ELECTRON, IRON, RUST, WATER, crumbs, electron, plate

from chb.figlib import BACK, FULL, figure, tint

COLOURS = "real"   # dark mode of the site keeps them


def joint(c, x, wet):
    """A horizontal section: the bar of iron, the sheet between, and the skin of copper."""
    plate(c, x, 0, x + 5.2, 0.55, COPPER, 0.15)
    sheet = (0.55, 1.0) if not wet else (0.55, 0.85)
    c.path([(x + 0.5, sheet[0]), (x + 4.7, sheet[0]), (x + 4.7, sheet[1]), (x + 0.5, sheet[1])], closed=True, width=0.4,
           fill=tint(WATER, 0.45) if wet else "#E6DDC4", layer=BACK)
    y = sheet[1]
    n = 30
    under = [(x + 0.8 + 3.6 * i / n, y + (0.42 * (1 - (2 * i / n - 1) ** 2) if wet else 0)) for i in range(n + 1)]
    c.path([*under, (x + 4.4, 2.55), (x + 0.8, 2.55)], closed=True, width=0.7, fill=tint(IRON, 0.35))
    if wet:
        crumbs(c, x + 0.95, x + 4.25, y - 0.02, 0.36, colour=RUST, n=170, seed=12)
        c.arrow((x + 1.0, 1.75), (x + 1.0, 0.35), color=ELECTRON, width=1.1)
        electron(c, (x + 1.0, 1.4), 0.15)


@figure("p2-12-boats-and-bridges", size=(FULL, 2.3), kind="drawing",
        alt="Two sections of a joint. As built: a bar of iron, a dry sheet of asbestos with shellac, and the copper skin "
            "below. A century later: the sheet holds salt water, the iron is eaten from below and rust fills the gap, and "
            "electrons go from the iron to the copper.")
def statue(c):
    for x, words, wet in ((0, "as built", False), (7.2, "a century later", True)):
        joint(c, x, wet)
        c.text((x + 2.6, 3.0), words)
        c.text((x + 2.6, 2.1), "bar of iron")
        c.text((x + 2.6, 0.27), "skin of copper", color="white")
    c.text((5.35, 0.78), "dry sheet", pos="right", gap=0)
    c.text((12.55, 0.72), "salt water", pos="right", gap=0)
    c.text((12.55, 1.35), "rust", pos="right", gap=0)
    c.segment((12.5, 1.35), (11.5, 1.08), color="ink", width=0.5)

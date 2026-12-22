"""P1, Chapter 1, fig:ato-no-colour. The words for a wire of copper and the words for one atom of it."""

from _p1_01 import ATOM, COPPER, NA, room

from chb.figlib import FULL, figure, tint

COLOURS = "real"   # dark mode of the site keeps them
assert f"{ATOM['Cu'] / NA * 1e22:.2f}" == "1.06" and f"{room('Cu') * 1e21:.4f}" == "0.0118"


@figure("p1-01-one-atom-has-no-colour", size=(FULL, 2.9), kind="drawing",
        alt="Left, a bent piece of copper wire with the words red, shiny, soft, hard to melt, conducts, 8.96 grams per cubic "
            "centimetre. Right, one ball with the words mass 1.06 times ten to the minus 22 grams, room 0.0118 cubic "
            "nanometres, takes part in reactions.")
def no_colour(c):
    way = [(0.3, 4.1), (1.3, 5.0), (2.3, 4.1), (3.3, 3.4), (4.3, 4.2), (5.3, 4.9)]
    c.path(way, smooth=True, color="black", width=12.5)
    c.path(way, smooth=True, color=tint(COPPER, 0.15), width=11)
    c.path([(x, y + 0.07) for x, y in way], smooth=True, color=tint(COPPER, 0.6), width=2)
    c.text((2.8, 5.75), "a piece of copper wire")
    for i, w in enumerate(("red", "shiny", "easy to bend", "can melt", "conducts a current", "8.96 g/cm³")):
        c.text((0.2 + 3.1 * (i % 2), 2.2 - 0.6 * (i // 2)), w, pos="right")
    c.segment((6.6, 0.4), (6.6, 6.0), color="muted", width=0.7)
    c.circle((9.8, 4.2), 0.75, fill=tint(COPPER, 0.3), width=0.8)
    c.text((9.8, 5.75), "one atom of it")
    for i, w in enumerate((r"\text{mass } 1.06\times10^{-22}\ \text{g}", r"\text{room } 0.0118\ \text{nm}^3",
                           r"\text{takes part in reactions}")):
        c.label((7.3, 2.2 - 0.6 * i), w, pos="right")

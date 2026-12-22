"""F3, Chapter 4, fig:tru-three-views-bias. A coin under a card, the crowd that moves, and the symbols."""

from _f3_04 import MEAN, READ, SPREAD, deviation, kitchen_scale, mean

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import school

COIN = 7.5
# The number of readings at each distance from the mean, in steps; made up, and the same for both crowds.
PILE = {-2: 1, -1: 3, 0: 5, 1: 3, 2: 1}
_e = [k for k, n in PILE.items() for _ in range(n)]
assert mean(_e) == 0 and abs(deviation([v + 9 for v in _e]) - deviation(_e)) < 1e-12


@figure("f3-04-three-views-bias", size=(FULL, 2.3), panels=3, cols=3, kind="three-views",
        alt="Three pictures of one bias. What you see: an apple on a card on a kitchen scale, with a coin under the card, "
            "and the display shows 157.5 grams. What the crowd does: a pile of dots round the dashed line of the true "
            "value, and the same pile moved to the right by b. What the symbols say: the mean is the true value plus b, "
            "b is 7.5 grams, and s stays the same.")
def three_views_bias(cs):
    see, crowd, says = ch.three_views(*cs)
    crowd.caption = "what the crowd does"
    top = kitchen_scale(see, 5, 0.8, "157.5 g", w=7.6, coin=True)
    school.apple(see, (5, top + 1.45), 3.1, color="#5E7F3A")
    see.text((0.3, 4.6), "card", pos="right", gap=0)
    see.segment((1.4, 4.2), (1.9, 3.15), color="muted", width=0.7)
    see.text((5.0, 8.1), "apple of 150.0 g", pos="center")
    see.text((9.7, 5.0), "coin", pos="left", gap=0, color=MEAN)
    see.arrow((8.9, 4.6), (5.8, 2.78), color=MEAN, width=0.8)

    def pile(x, y, colour):
        for k, n in PILE.items():
            for j in range(n):
                crowd.point((x + 0.5 * k, y + 0.45 + 0.42 * j), color=colour, r=1.7)

    crowd.path([(2.4, 0.9), (2.4, 8.1)], color="ink", width=0.8, dash="dashed")
    crowd.text((0.4, 8.45), "true value", pos="right", gap=0)
    for y in (5.0, 1.2):
        crowd.segment((0.4, y), (9.6, y), width=0.5)
    pile(2.4, 5.0, READ)
    pile(7.0, 1.2, READ)
    crowd.text((4.6, 5.9), "no coin", pos="right", gap=0)
    crowd.text((3.4, 1.8), "coin", pos="right", gap=0)
    crowd.arrow((2.4, 4.2), (7.0, 4.2), color=MEAN, width=1.2)
    crowd.label((4.7, 4.2), "b", pos="above", color=MEAN)

    says.label((5.0, 7.2), r"\bar{x} \approx x_\mathrm{true} + b", pos="center")
    says.label((5.0, 5.2), rf"b = {COIN}\ \mathrm{{g}}", pos="center", color=MEAN)
    says.text((5.0, 3.0), "same width as before:", pos="center")
    says.label((5.0, 1.7), "s", pos="center", color=SPREAD)

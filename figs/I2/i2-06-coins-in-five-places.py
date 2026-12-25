"""I2, Chapter 6, fig:spn-board. The board of the paper lab: three low places, two high places, a card for two prices and six pieces to cut out."""

from _i2_06 import AIMS, BETWEEN, METAL, boxes, page, panel, say, tint
from chb.figlib import FULL, figure


@figure("i2-06-coins-in-five-places", size=(FULL, 3.55), aspect="auto", kind="drawing",
        alt="A board with three low places and two high places as empty circles. Beside it is a card with two blanks: a step up costs, a pair costs. Below are six round pieces, each with an arrow, to cut out.")
def coins_in_five_places(c):
    page(c, FULL, 3.55)
    panel(c, 0.1, 2.6, 8.4, 8.9)
    say(c, 0.4, 8.5, "Board", pos="right", bold=True)
    for y, hue, xs, words in ((6.6, AIMS, (3.35, 5.65), "two high places"), (3.9, BETWEEN, (2.2, 4.5, 6.8), "three low places")):
        for x in xs:
            c.rounded_rect(x - 0.8, y - 0.8, x + 0.8, y + 0.8, 0.12, color=hue, width=1.6, fill=tint(hue, 0.92))
        say(c, 0.4, y + 1.15, words, pos="right", hue=hue, small=True)
    panel(c, 8.7, 4.7, 13.3, 8.9)
    say(c, 9.0, 8.5, "Card with two prices", pos="right", bold=True)
    for y, words in ((7.3, "a step up costs"), (5.9, "a pair costs")):
        say(c, 9.0, y, words, pos="right")
        c.rounded_rect(12.0, y - 0.42, 13.0, y + 0.42, 0.06, color=METAL, width=1.1)
    say(c, 8.75, 3.6, "Put a new pair of prices on the card", pos="right", hue="muted", small=True)
    say(c, 8.75, 3.15, "for each round of the table.", pos="right", hue="muted", small=True)
    for k in range(6):
        x = 1.0 + 1.6 * k
        c.circle((x, 1.2), 0.66, fill="white", color="ink", width=1.2, dash="dashed")
        boxes.spin(c, x, 1.2, "u", height=0.75)
    say(c, 10.0, 1.45, "Cut out these six pieces.", pos="right", hue="muted", small=True)
    say(c, 10.0, 1.0, "Turn one over for a pair.", pos="right", hue="muted", small=True)

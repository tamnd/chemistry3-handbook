"""F6, Chapter 8, fig:smo-oxygen-eight. Acetic acid after Couper with O of weight 8, and with O of weight 16."""

from _f6_08 import FULL, GREY, INK, OXYGEN, SOURCE, arrow, canvas, card, dots, figure, say, tint

EIGHT, SIXTEEN = [8] * 4, [16] * 2
assert sum(EIGHT) == sum(SIXTEEN) == 32


def acid(c, x, y, eight):
    """The formula of acetic acid in the manner of page 114: C above C, and the neighbours at the right."""
    put = lambda u, v, words, colour=INK: c.text((x + u, y + v), words, color=colour, size="normalsize")
    put(0, 0.55, "C")
    put(0, -0.85, "C")
    dots(c, (x, y + 0.4), (x, y - 0.7), n=4)
    dots(c, (x + 0.12, y + 0.65), (x + 0.8, y + 0.85))
    dots(c, (x + 0.12, y + 0.45), (x + 0.8, y + 0.15))
    dots(c, (x + 0.12, y - 0.85), (x + 0.8, y - 0.85))
    put(1.0, 0.9, "O", OXYGEN)
    if eight:
        dots(c, (x + 1.1, y + 0.9), (x + 1.75, y + 0.9))
        put(1.92, 0.9, "O", OXYGEN)
        put(2.2, 0.9, "H")
    else:
        put(1.28, 0.9, "H")
    put(1.0 + (0.1 if eight else 0), 0.1, "O$^2$" if eight else "O", OXYGEN)
    put(1.1, -0.85, "H$^3$")


@figure("f6-08-oxygen-eight", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Acetic acid twice. At the left, after Couper, with the atomic weight 8 for oxygen: four O, drawn as four boxes of 8. At the right with the atomic weight 16: two O, drawn as two boxes of 16. Both rows of boxes are equally long, 32.")
def scales(c):
    canvas(c, FULL, 2.0)
    for x0, eight, head in ((0.1, True, "Couper: O = 8"), (7.15, False, "today: O = 16")):
        card(c, x0, 0.05, x0 + 6.2, 5.0, GREY, 1.0)
        say(c, x0 + 3.1, 4.65, head, color=SOURCE if eight else INK)
        acid(c, x0 + 2.05, 3.05, eight)
        parcels, unit, left = (EIGHT if eight else SIXTEEN), 5.0 / 32, x0 + 0.6
        for w in parcels:
            c.polygon([(left, 0.75), (left + w * unit, 0.75), (left + w * unit, 1.35), (left, 1.35)], color=OXYGEN, fill=tint(OXYGEN, 0.75), width=1.0)
            say(c, left + w * unit / 2, 1.05, str(w))
            left += w * unit
        say(c, x0 + 3.1, 0.38, "all the oxygen: 32", color=GREY)
    arrow(c, (6.4, 1.05), (7.05, 1.05), GREY)
    arrow(c, (7.05, 1.05), (6.4, 1.05), GREY)

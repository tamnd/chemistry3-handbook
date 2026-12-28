"""P10, Chapter 7, section 8. A date is not a label on a bone."""

from _p10_07 import CARBON, COUNT, CURVE, INK, RIGHT, WRONG, bone, card, cross, daughter, draw_curve, hook, leaf, mother, page, words

from chb.figlib import FULL, figure

H = 2.7
COLOURS = "real"


@figure("p10-07-error-date-on-a-label", size=(FULL, H), kind="drawing",
        alt="Left, crossed out, a bone with a label on a string that says 2,250 years old. Right, with a hook, three small pictures: discs that are counted, a dead leaf for the event, and a piece of the curve for the history of the air.")
def draw(c):
    page(c, FULL, H)
    card(c, 0.1, 0.1, 5.4, 6.75, None, WRONG)
    cross(c, 0.6, 6.25, 0.2, width=2.4)
    bone(c, 2.5, 4.35, 1.2, 10)
    c.path([(3.3, 4.5), (3.6, 3.7), (3.35, 3.05)], color=INK, width=0.9)
    c.polygon([(2.0, 2.95), (2.25, 3.2), (4.75, 3.2), (4.75, 2.1), (2.25, 2.1), (2.0, 2.35)], fill="#FFFFFF", color=INK, width=1.0)
    words(c, 3.45, 2.65, ["2,250", "years old"])
    words(c, 2.75, 0.85, "The date is in the bone.", colour=WRONG)
    card(c, 5.7, 0.1, 13.35, 6.75, None, RIGHT)
    hook(c, 6.2, 6.25)
    for k, (x, y) in enumerate(((6.4, 4.5), (6.9, 4.5), (7.4, 4.5), (6.4, 3.95), (6.9, 3.95), (7.4, 3.95), (6.4, 3.4), (6.9, 3.4), (7.4, 3.4))):
        (daughter if k in (1, 6) else mother)(c, x, y, 0.16, CARBON)
    leaf(c, 9.6, 3.95, 0.75, 28)

    def at(y, v):
        return 11.2 + 1.8 * (y + 450) / 300, 3.05 + 1.9 * (v - 2060) / 400

    c.path([at(-450, 2460), at(-450, 2060), at(-145, 2060)], width=1.0)
    draw_curve(c, at, -450, -150, step=4)
    for x, what, colour in ((6.95, ["a count"], COUNT), (9.55, ["an event"], "#2B7A3D"), (12.1, ["a history", "of the air"], CURVE)):
        words(c, x, 2.35, what, colour=colour)
    for x in (8.2, 10.75):
        words(c, x, 3.95, r"\textbf{+}")
    words(c, 9.5, 0.85, "The date is what we conclude from them.", colour=RIGHT)

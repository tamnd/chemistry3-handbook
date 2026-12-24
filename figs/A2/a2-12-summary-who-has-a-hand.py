"""A2, Chapter 12, fig:hnd-summary. Four witnesses without a hand, and three that bring a hand or a direction."""

from _a2_12 import FULL, GREY, LIGHT, ONE, dial, figure, page, sign, tint, two_lines, words

ROWS = (("turned light", "how much,", "if it is clean?"), ("a helper with a hand", "how much,", "dirt or not?"), ("a crystal, a heavy atom", "which letter,", "in this crystal?"))


@figure("a2-12-summary-who-has-a-hand", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Left: a grey frame with the signs of the mass, the infrared, the carbon and the proton witness and the words no hand, one substance. Right: three green frames. Turned light: "
            "how much, if it is clean? A helper with a hand: how much, dirt or not? A crystal with a heavy atom: which letter, in this crystal?")
def summary(c):
    page(c, FULL, 2.7)
    c.rounded_rect(0.1, 0.2, 5.0, 6.1, 0.15, color=GREY, fill=tint(GREY, 0.92), width=1.0)
    words(c, 2.55, 6.45, "no hand")
    for k, (who, name) in enumerate((("mass", "mass"), ("infrared", "infrared"), ("carbon", "carbon"), ("proton", "proton"))):
        sign(c, who, 0.85, 5.35 - 0.98 * k, 0.28)
        words(c, 1.5, 5.35 - 0.98 * k, name, pos="right")
    c.segment((0.4, 1.6), (4.7, 1.6), color=GREY, width=0.8)
    words(c, 2.55, 1.15, "two bottles look")
    words(c, 2.55, 0.7, "like one substance")
    words(c, 9.35, 6.45, "a hand or a direction")
    for k, (name, a, b) in enumerate(ROWS):
        y = 5.2 - 2.0 * k
        c.rounded_rect(5.35, y - 0.9, 13.36, y + 0.9, 0.15, color=ONE, fill=tint(ONE, 0.92), width=1.0)
        if k == 0:
            dial(c, 6.4, y, -35, 0.6)
        elif k == 1:
            two_lines(c, 5.6, 7.2, y - 0.6, 0.95, 1.0, 0.3, name=lambda a: "", most=1.0, width=3.0)
        else:
            c.path([(5.85, y - 0.05), (6.4, y + 0.65), (6.95, y - 0.05), (6.4, y - 0.65)], closed=True, color="ink", fill=tint(LIGHT, 0.8), width=1.1)
            c.path([(5.85, y - 0.05), (6.35, y + 0.03), (6.95, y - 0.05)], color="ink", width=0.8)
            c.path([(6.4, y + 0.65), (6.35, y + 0.03), (6.4, y - 0.65)], color="ink", width=0.8)
        words(c, 7.5, y + 0.4, name, pos="right")
        words(c, 7.5, y - 0.05, a, "mutedtext", pos="right")
        words(c, 7.5, y - 0.47, b, "mutedtext", pos="right")

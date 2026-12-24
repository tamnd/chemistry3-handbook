"""I2, Chapter 1, fig:wer-cards. One set of cards, and salt 2 laid out by both rules."""

from _i2_01 import f, page, panel, tint

from chb.figlib import FULL, figure

COLOURS = "real"
METAL, AMMONIA, CHLORINE = "#334155", "#2563EB", "#15803D"


def card(c, x, y, words, hue, w=0.46, h=0.36):
    c.rounded_rect(x - w, y - h, x + w, y + h, 0.07, color=hue, width=1.1, fill=tint(hue, 0.84))
    c.text((x, y), f(words), gap=0, color=hue)


@figure("i2-01-cards-of-ions", size=(FULL, 3.0), aspect="auto", kind="story",
        alt="Above, one set of paper cards: one metal, six ammonia, four chlorine. Below on the left, the chain rule: a cobalt card with one "
            "chlorine above it, one after one ammonia below it, and one after four ammonia on the right. Two chlorine cards are loose. Below "
            "on the right, the bracket rule: five ammonia and one chlorine on six places round the cobalt, two chlorine cards outside.")
def cards_of_ions(c):
    page(c, FULL, 3.0)
    c.text((0.15, 7.05), "one set:", pos="right", gap=0, color="muted")
    card(c, 2.4, 7.05, "Co", METAL)
    for k in range(6):
        card(c, 3.6 + 1.02 * k, 7.05, "NH3", AMMONIA)
    for k in range(4):
        card(c, 9.95 + 1.0 * k, 7.05, "Cl", CHLORINE, w=0.42)
    panel(c, 0.1, 0.1, 6.65, 6.25)
    panel(c, 6.8, 0.1, 13.36, 6.25)
    c.text((0.35, 5.85), r"\textbf{the chain}", pos="right", gap=0)
    c.text((7.05, 5.85), r"\textbf{the bracket}", pos="right", gap=0)
    x, y = 1.0, 3.5
    card(c, x, y, "Co", METAL)
    card(c, x, y + 0.9, "Cl", CHLORINE)
    card(c, x, y - 0.9, "NH3", AMMONIA)
    card(c, x, y - 1.8, "Cl", CHLORINE)
    for k in range(4):
        card(c, x + 0.98 * (k + 1), y, "NH3", AMMONIA)
    card(c, x + 4.88, y, "Cl", CHLORINE, w=0.4)
    c.text((3.9, 2.0), "two stand at the end of", gap=0)
    c.text((3.9, 1.5), "ammonia: they stay behind", gap=0)
    x, y = 9.1, 3.3
    card(c, x, y, "Co", METAL)
    around = ((0, 1.2, "Cl"), (0, -1.2, "NH3"), (-1.25, 0.6, "NH3"), (1.25, 0.6, "NH3"), (-1.25, -0.6, "NH3"), (1.25, -0.6, "NH3"))
    assert sum(k == "NH3" for _, _, k in around) == 5
    for dx, dy, kind in around:
        card(c, x + dx, y + dy, kind, CHLORINE if kind == "Cl" else AMMONIA)
    c.rounded_rect(x - 1.95, y - 1.8, x + 1.95, y + 1.8, 0.12, color="ink", width=1.3)
    for dy in (0.6, -0.6):
        card(c, 12.35, y + dy, "Cl", CHLORINE)
    c.text((10.1, 0.75), "two find no place: they stay behind", gap=0)

"""I2, Chapter 1, fig:wer-opening. Four sealed tubes with coloured crystals in an old cupboard."""

from _i2_01 import FOUR, crystals, f, page, tint

from chb.figlib import FULL, figure

COLOURS = "real"
WOOD, INK, PAPER = "#8B5E34", "#6B3F12", "#F3E3C3"


@figure("i2-01-opening-four-crystals", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="A closed cupboard with a glass front. On its shelf stand four sealed tubes with crystals: yellow, labelled luteo; rose, labelled "
            "roseo; purple, labelled purpureo; green, labelled praseo. Under them stand the formulas of 1890, cobalt chloride with six, five, "
            "five and four ammonia, the rose one with one water, and the formulas of today with square brackets.")
def opening_four_crystals(c):
    page(c, FULL, 3.1)
    c.rounded_rect(0.1, 2.0, 13.36, 7.75, 0.12, fill=tint(WOOD, 0.45), color=INK, width=1.4)
    c.rounded_rect(0.45, 2.4, 13.01, 7.4, 0.05, fill="#F8FAFC", color=INK, width=1.0)
    c.polygon([(0.45, 2.4), (13.01, 2.4), (13.01, 2.75), (0.45, 2.75)], fill=tint(WOOD, 0.3), color=INK, width=0.8)
    c.circle((13.18, 4.9), 0.08, fill=INK, color=INK, width=0.5)
    for k, (name, _, colour, _, _, old, new, _) in enumerate(FOUR):
        x = 1.95 + 3.2 * k
        r, low, high = 0.62, 2.8, 6.6
        c.path([(x - r, low + 0.25), (x - r, high - 0.5), (x - 0.12, high - 0.05), (x - 0.1, high + 0.35), (x + 0.1, high + 0.35),
                (x + 0.12, high - 0.05), (x + r, high - 0.5), (x + r, low + 0.25), (x + r - 0.2, low + 0.02), (x - r + 0.2, low + 0.02)],
               fill="#EFF6FF", color="#475569", width=1.3, closed=True)
        crystals(c, x - r + 0.08, x + r - 0.08, low + 0.06, 28, colour, seed=k + 3, s=0.2, slope=0)
        c.rounded_rect(x - 0.95, 4.55, x + 0.95, 5.3, 0.04, fill=PAPER, color="#B08D57", width=0.8)
        c.text((x, 4.92), rf"\strut \textit{{{name}}}", color=INK, gap=0)
        c.label((x, 1.42), f(old), pos="center", gap=0, color="mutedtext")
        c.label((x, 0.55), f(new), pos="center", gap=0)
    for x in (2.2, 8.6):
        c.path([(x, 7.2), (x + 0.75, 6.75)], color="#CBD5E1", width=1.2)
        c.path([(x + 0.3, 7.25), (x + 1.35, 6.65)], color="#CBD5E1", width=1.2)

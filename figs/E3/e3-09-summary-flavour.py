"""E3, Chapter 9, fig:nos-summary. Three witnesses and what reaches each of them."""

from _e3_09 import (
    FULL,
    HOT,
    NERVE,
    SMELL,
    SUGAR,
    TASTE,
    WATER,
    ball,
    chip,
    figure,
    hexagon,
    ion,
    lines,
    page,
    panel,
    words,
)


@figure("e3-09-summary-flavour", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="Three cards side by side. The tongue is reached by ions and molecules in water and has five words. The nose is reached by molecules "
            "in the air and has thousands of smells. The nerve is reached by heat, cold, capsaicin and menthol and reports burn and cool. "
            "Three arrows go down to the word flavour.")
def summary(c):
    page(c, FULL, 2.95)
    cards = ((2.35, "the tongue", TASTE, ("dissolved in water", "five words")), (6.73, "the nose", SMELL, ("flying in the air", "a pattern for each smell")), (11.11, "the nerve", NERVE, ("heat, cold and two guests", "burn and cool")))
    for x, name, color, (how, says) in cards:
        panel(c, x - 2.1, 2.0, x + 2.1, 6.7, color, 0.94)
        words(c, x, 7.05, name, color=color)
        words(c, x, 3.35, how)
        words(c, x, 2.5, says, color=color)
        c.path([(x, 1.92), (6.73 + (x - 6.73) * 0.42, 1.12)], color=color, width=1.8, arrow="->")
    ion(c, 1.3, 5.6, "Na^+", WATER, 0.3)
    ion(c, 2.35, 5.0, "H^+", WATER, 0.3)
    hexagon(c, 3.35, 5.6, 0.28, SUGAR)
    for dx, dy in ((-1.3, 4.6), (-0.8, 5.4), (-0.2, 4.8), (0.2, 5.9), (0.8, 5.1), (1.3, 5.8)):
        ball(c, 6.73 + dx, dy, 0.12)
    chip(c, 10.1, 5.8, "43 °C", HOT, wide=1.5)
    chip(c, 12.1, 5.8, "20 °C", WATER, wide=1.5)
    chip(c, 10.1, 4.8, "capsaicin", HOT, wide=1.8)
    chip(c, 12.1, 4.8, "menthol", WATER, wide=1.8)
    c.rounded_rect(4.3, 0.2, 9.16, 1.0, 0.15, fill="white", color="ink", width=1.4)
    lines(c, 6.73, 0.6, ("flavour",))

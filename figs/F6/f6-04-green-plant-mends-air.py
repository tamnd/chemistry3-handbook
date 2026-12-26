"""F6, Chapter 4, fig:phg-mint. The round of phlogiston in 1773, and the two glasses of Priestley, with a plant and without one."""

from _f6_04 import FULL, GREY, LEAF, WATER, WOOD, bell, candle, card, figure, horse, marks, page, plant, say, tint


@figure("f6-04-green-plant-mends-air", size=(FULL, 3.05), aspect="auto", kind="drawing",
        alt="On the left a round: from a candle and from a horse arrows go up to a frame with the word air and grey marks. From the "
            "air an arrow goes down to a green plant. From the plant arrows go to the candle, with the words wax and wood, and to "
            "the horse, with the word food. On the right two glass bells: in one a sprig of mint and a burning candle, in the other "
            "no plant and a candle that has gone out.")
def green_plant_mends_air(c):
    page(c, FULL, 3.05)
    card(c, 0.1, 0.12, 8.75, 7.62, GREY, k=0.97)
    say(c, 4.42, 7.25, r"\textbf{the round}", size="normalsize")
    c.rounded_rect(2.2, 5.65, 6.65, 6.75, 0.4, color=WATER, width=1.0, fill=tint(WATER, 0.8))
    say(c, 4.42, 6.2, "the air", size="normalsize")
    marks(c, [(2.6, 6.2), (2.95, 5.95), (3.2, 6.4), (3.45, 6.05), (5.4, 6.05), (5.7, 6.4), (5.95, 5.95), (6.25, 6.25)])
    plant(c, 4.42, 1.35, 1.75)
    c.segment((3.7, 1.33), (5.15, 1.33), color=WOOD, width=1.6)
    say(c, 4.42, 0.75, "the plant takes it")
    candle(c, 1.1, 1.35, 1.0, 0.34, f=0.62)
    say(c, 1.25, 0.75, "the fire gives it")
    horse(c, 7.55, 1.35, 0.82)
    say(c, 7.35, 0.75, "the horse gives it")
    c.arrow((1.15, 3.45), (2.3, 5.5), color=GREY, width=1.7)
    c.arrow((7.3, 3.3), (6.5, 5.5), color=GREY, width=1.7)
    c.arrow((4.42, 5.5), (4.42, 3.45), color=GREY, width=1.7)
    marks(c, [(1.5, 4.55), (2.05, 4.35), (7.2, 4.5), (4.7, 4.75), (4.15, 4.3)])
    c.arrow((3.45, 2.1), (1.75, 2.1), color=LEAF, width=1.5)
    say(c, 2.6, 2.4, "wood", color=LEAF)
    c.arrow((5.4, 2.1), (6.35, 2.1), color=LEAF, width=1.5)
    say(c, 5.85, 2.4, "food", color=LEAF)
    for y, words, green in ((4.35, "with mint", True), (0.75, "without mint", False)):
        c.segment((9.2, y), (13.3, y), color=WOOD, width=1.8)
        bell(c, 9.75, 12.75, y + 0.02, 2.55)
        say(c, 11.25, y - 0.35, words, size="normalsize")
        if green:
            plant(c, 10.55, y + 0.03, 1.4)
        candle(c, 11.75, y + 0.03, 0.8, 0.3, lit=green, f=0.55)

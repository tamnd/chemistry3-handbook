"""I2, Chapter 1, fig:wer-check-chain. The parts of a platinum salt, to be joined by the reader."""

from _i2_01 import AMMONIA, ball, metal, page

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("i2-01-check-draw-the-chain", size=(FULL, 1.0), aspect="auto", kind="structure",
        alt="Loose parts, not joined: one platinum with two short open lines for its two hands, four ammonia and two chlorine.")
def check_draw_the_chain(c):
    page(c, FULL, 1.0)
    y = 1.6
    metal(c, (1.7, y), "Pt", 0.42)
    c.segment((1.28, y), (0.8, y), width=1.4)
    c.segment((2.12, y), (2.6, y), width=1.4)
    for k in range(4):
        ball(c, (4.6 + 1.1 * k, y), "NH3", AMMONIA, 0.42)
    for k in range(2):
        ball(c, (10.6 + 1.1 * k, y), "Cl", "#15803D", 0.42)
    for x, words in ((1.7, "one platinum, two hands"), (6.25, "four ammonia"), (11.15, "two chlorine")):
        c.text((x + (0.35 if x < 2 else 0), 0.55), words, gap=0, color="muted")

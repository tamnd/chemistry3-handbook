"""O1, Chapter 6, fig:mir-tube. Three tubes with the same sugar water, 0.50 g in each mL, and the dial behind each of them."""

from _o1_06 import LIGHT, SUGAR, dial, page, side_film, sweep, tint, tube, words

from chb.figlib import FULL, figure

COLOURS = "real"
RHO = 0.50                                               # g/mL
TUBES = (5, 10, 15)                                      # cm


@figure("o1-06-light-turns-in-the-tube", size=(FULL, 2.45), aspect="auto", kind="apparatus",
        alt="Three tubes of 5, 10 and 15 cm with the same solution of sugar. A dial with an upright arrow stands before each tube. Behind the tubes "
            "the arrow is turned with the clock by 17, 33 and 50 degrees.")
def three(c):
    page(c, FULL, 2.45)
    for k, length in enumerate(TUBES):
        y = 5.05 - 1.95 * k
        angle = SUGAR * length / 10 * RHO
        side_film(c, 0.55, y, 0.55)
        dial(c, 1.6, y, 0, r=0.5)
        x0, x1 = 2.6, 2.6 + 0.45 * length
        c.segment((0.6, y), (11.0, y), color=tint(LIGHT, 0.45), width=2.4, layer=0)
        tube(c, x0, x1, y, 0.36)
        words(c, (x0 + x1) / 2, y - 0.66, f"{length} cm")
        dial(c, 11.4, y, angle, r=0.62, ghost=0)
        sweep(c, 11.4, y, 0.74, 0, angle)
        words(c, 12.85, y, f"+{angle:.0f}°", LIGHT)

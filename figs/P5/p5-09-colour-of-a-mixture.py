"""P5, Chapter 9, fig:cfl-mixture. The light behind the carrot dye, behind chlorophyll a, and behind both in one glass."""

from _p5_09 import FULL, W, colour, dye, figure, page, say, says, square, strip

H = 2.45


@figure("p5-09-colour-of-a-mixture", size=(FULL, H), kind="spectrum",
        alt="Three strips from 400 to 700 nm. Behind the carrot dye the light from 420 to 490 nm is weak, and the square beside it is yellow. Behind chlorophyll a the light near 430 and near 660 nm is weak, and the square is a pale green. Behind both the whole violet and blue and the red near 660 nm are weak, and the square is a yellow-green.")
def draw(c):
    page(c, FULL, H)
    x0, x1 = 3.1, 11.0
    one, two = (10 ** (-dye(n) / dye(n).max()) for n in ("beta_carotene", "chlorophyll_a"))
    say(c, (x0 + x1) / 2, 5.85, "light that passes", pos="center", color="mutedtext")
    say(c, x1 + 1.2, 5.85, "you see", pos="center", color="mutedtext")
    for k, (name, t) in enumerate((("carrot dye", one), ("chlorophyll a", two), ("both", one * two))):
        y = 5.0 - 1.15 * k
        strip(c, x0, x1, y - 0.36, y + 0.36, t)
        c.polygon([(x0, y - 0.36), (x1, y - 0.36), (x1, y + 0.36), (x0, y + 0.36)], color="ink", width=0.6)
        say(c, x0 - 0.2, y, name, pos="left")
        square(c, x1 + 1.2, y, colour(t), 0.74)
        if k < 2:
            say(c, x0 - 1.0, y - 0.58, ("times", "gives")[k], pos="center", size="footnotesize", color="mutedtext")
    for nm in range(400, 701, 50):
        a = x0 + (x1 - x0) * (nm - 400) / 300
        c.segment((a, 2.34), (a, 2.22), width=0.7)
        say(c, a, 1.95, str(nm), pos="center", size="footnotesize")
    say(c, x0, 1.35, "wavelength in nm", color="mutedtext")
    says(c, W - 0.3, 0.45, "computed, each dye with the absorbance 1 at its top")

"""P5, Chapter 9, fig:cfl-layers. The light behind 1, 2, 4 and 10 layers of the model leaf."""

from _p5_09 import FULL, W, colour, figure, leaf, page, say, says, square, strip

H = 2.65


@figure("p5-09-layers-of-a-model-leaf", size=(FULL, H), kind="drawing",
        alt="Five strips from 400 to 700 nm. The first is the lamp with all colours. Behind one layer the blue and the red at 660 nm are weak. Behind two and four layers they are black, and green stays. Behind ten layers a darker green and a red at the end are left. The squares beside the strips go from a light yellow-green to a dark green.")
def draw(c):
    page(c, FULL, H)
    x0, x1 = 2.35, 10.6
    say(c, x1 + 1.35, 6.35, "you see", pos="center", color="mutedtext")
    say(c, (x0 + x1) / 2, 6.35, "light that passes", pos="center", color="mutedtext")
    for k, n in enumerate((0, 1, 2, 4, 10)):
        y = 5.4 - 0.95 * k
        t = 10 ** -leaf(n)
        strip(c, x0, x1, y - 0.33, y + 0.33, t)
        c.polygon([(x0, y - 0.33), (x1, y - 0.33), (x1, y + 0.33), (x0, y + 0.33)], color="ink", width=0.6)
        say(c, x0 - 0.2, y, ("the lamp", "1 layer", "2 layers", "4 layers", "10 layers")[k], pos="left")
        square(c, x1 + 1.35, y, colour(t), 0.68)
    for nm in range(400, 701, 50):
        a = x0 + (x1 - x0) * (nm - 400) / 300
        c.segment((a, 1.27), (a, 1.17), width=0.7)
        say(c, a, 0.93, str(nm), pos="center", size="footnotesize")
    say(c, x0, 0.4, "wavelength in nm", color="mutedtext")
    says(c, W - 0.3, 0.4, "computed for an invented mixture")

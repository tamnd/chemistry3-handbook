"""P5, Chapter 9, fig:cfl-opening. A carrot, a leaf and salt in white light, and the light that comes back."""

from _p5_09 import FULL, W, figure, leaf, np, page, say, says, strip
from _shapes_09 import ORANGE_T, carrot, green_leaf, salt

H = 2.35


@figure("p5-09-opening-carrot-leaf-salt", size=(FULL, H), kind="drawing",
        alt="A carrot, a leaf and a heap of salt. Under each one a strip shows the light that comes back. The carrot sends back green, yellow, orange and red and no blue. The leaf sends back a weak blue-green, much green and yellow, and a little red at the end. The salt sends back all colours.")
def draw(c):
    page(c, FULL, H)
    w = 3.7
    for k, (name, t) in enumerate((("orange", ORANGE_T), ("green", 10 ** -leaf(2)), ("white", None))):
        x = 0.45 + k * (w + 0.75)
        m = x + w / 2
        if k == 0:
            carrot(c, m - 0.25, 4.55, 0.95)
        elif k == 1:
            green_leaf(c, m + 0.1, 4.55, 1.15, turn=12)
        else:
            salt(c, m, 3.95, 1.1)
        strip(c, x, x + w, 1.75, 2.65, t)
        c.polygon([(x, 1.75), (x + w, 1.75), (x + w, 2.65), (x, 2.65)], color="ink", width=0.7)
        say(c, m, 3.15, "it looks " + name, pos="center")
        for nm in (400, 500, 600, 700):
            a = x + w * (nm - 400) / 300
            c.segment((a, 1.75), (a, 1.65), width=0.7)
            say(c, a, 1.4, str(nm), pos="center", size="footnotesize")
    say(c, 0.45, 0.65, "wavelength of the light that comes back, in nm", color="mutedtext")
    says(c, W - 0.3, 0.65, "computed for the carrot and the leaf")

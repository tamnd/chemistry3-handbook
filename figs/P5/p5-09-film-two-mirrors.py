"""P5, Chapter 9, fig:cfl-film. One film with two mirrors, and the two waves for two wavelengths."""

import math

from _p5_09 import FULL, GREY, W, WAVES, colour, figure, film, page, say, says, square, tint, visible

H = 3.1


@figure("p5-09-film-two-mirrors", size=(FULL, H), kind="drawing",
        alt="Left, a film 300 nm thick between two surfaces. A ray comes from the upper left. One part turns back at the upper face. The other part goes down, turns back at the lower face and leaves beside the first. Right, two pairs of waves. For 532 nm the crests of both waves stand under each other, and the light is bright. For 399 nm a crest stands over a trough, and the light is gone. Below, squares with the computed colours of films from 200 to 500 nm.")
def draw(c):
    page(c, FULL, H)
    lo, hi = 3.3, 4.75
    c.polygon([(0.4, lo), (6.0, lo), (6.0, hi), (0.4, hi)], color=GREY, width=1.0, fill=tint("#5B8DB8", 0.85))
    c.arrow((0.75, 7.3), (1.95, hi), width=1.5)
    c.arrow((1.95, hi), (3.15, 7.3), color=visible(532), width=1.5)
    c.segment((1.95, hi), (2.45, lo), width=1.1)
    c.segment((2.45, lo), (2.95, hi), width=1.1)
    c.arrow((2.95, hi), (4.15, 7.3), color=visible(532), width=1.5)
    say(c, 1.55, 6.9, "light", pos="right", size="small")
    say(c, 3.25, 7.05, "1")
    say(c, 4.25, 7.05, "2")
    say(c, 3.75, 5.15, "upper mirror")
    say(c, 3.75, 2.95, "lower mirror")
    c.arrow((5.6, lo), (5.6, hi), color="mutedtext", width=0.8, both=True)
    say(c, 5.5, (lo + hi) / 2, "300 nm", pos="left")
    way = 2 * 300 * 1.33
    for k, (nm, word) in enumerate(((532, "crest on crest: bright"), (399, "crest on trough: dark"))):
        y = 6.75 - 2.15 * k
        x = 7.0
        say(c, x, y + 0.55, f"{nm} nm, {word}")
        for j, turn in enumerate((0.5, way / nm)):
            c.path([(x + 5.6 * t / 160, y - 0.62 * j - 0.05 + 0.24 * math.sin(2 * math.pi * (3 * t / 160 * 532 / nm - turn))) for t in range(161)], color=visible(max(nm, 400)), width=1.4)
            say(c, x + 5.75, y - 0.62 * j - 0.05, str(j + 1))
    say(c, 0.4, 1.75, "thickness of the film, and the colour from above:")
    for k, t in enumerate((200, 300, 400, 500)):
        x = 7.6 + 1.6 * k
        square(c, x, 1.75, colour(film(WAVES, t), True), 0.7, f"{t} nm")
    says(c, W - 0.3, 0.35, "computed for a film of water")

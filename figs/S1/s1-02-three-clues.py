"""S1, Chapter 2, fig:mat-three-clues. Three clues: look, touch, knock."""

from _s1 import INK, Art, box, card, hand, page, person, spline, thing

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-02-three-clues", size=(FULL, 2.5), kind="drawing",
        alt="Three cards with a word on each. Look: Mai looks at a large board of wood with brown lines. Touch: Sam has his hand on a violet towel. "
            "Knock: Mai knocks on a door with her hand, and three small curved lines show the sound.")
def three_clues(c):
    page(c, FULL, 2.5)
    x = [0.05 + 4.5 * k for k in range(3)]
    for k, w in enumerate(("look", "touch", "knock")):
        card(c, x[k], 0.05, x[k] + 4.36, 6.3, w, fill="#FFF6E3")
    y = 1.15
    a = Art(c)
    a.made(box(2.65, y, 4.15, y + 4.6, 0.05), "wood", 90)
    person(c, "mai", (1.35, y), 0.62, left=(-1.0, 2.0), right=(1.0, 2.0), look=(1.2, 0))
    for k in range(4):                                      # from her eyes to the lines of the wood
        a.stroke([(2.12 + 0.24 * k, y + 3.18), (2.24 + 0.24 * k, y + 3.18)], INK, 1.8, soft=False)
    thing(Art(c, (x[1] + 3.1, y + 1.0), 1.05), "towel", "cloth")
    p = person(c, "sam", (x[1] + 1.2, y), 0.62, left=(-1.0, 2.0), right=(2.45, 3.6), look=(1.2, -0.8))
    hand(p, "sam", (2.45, 3.6))
    a.made(box(x[2] + 2.65, y, x[2] + 4.1, y + 4.6, 0.05), "wood", 90, seed=3)
    a.dot((x[2] + 3.85, y + 2.1), 0.15, "#DDAE74", "#7A4B22", 1.1)
    p = person(c, "mai", (x[2] + 1.15, y), 0.62, left=(-1.0, 2.0), right=(2.35, 4.2), look=(1.2, -0.3))
    hand(p, "mai", (2.35, 4.2))
    for r in (0.35, 0.6, 0.85):
        a.stroke(spline([(x[2] + 2.75 + 0.75 * r, y + 2.6 - 0.75 * r), (x[2] + 2.75 + r, y + 2.6), (x[2] + 2.75 + 0.75 * r, y + 2.6 + 0.75 * r)], closed=False), INK, 1.8, soft=False)

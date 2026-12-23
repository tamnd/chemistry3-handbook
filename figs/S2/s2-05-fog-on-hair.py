"""S2, Chapter 5, fig:stm-fog-on-hair. Mai and Grandfather come out of the fog hand in hand, and small drops are on her hair."""

from _s2 import GRASS, WATER_EDGE, Art, box, ground, page, person
from _s2_steam import whitecloud

from chb.figlib import FULL, MAIN, figure

COLOURS = "real"


@figure("s2-05-fog-on-hair", size=(FULL, 3.3), kind="story",
        alt="Mai and Grandfather walk hand in hand out of a large white fog. Many small clear drops are on the black hair of Mai, and she looks up in surprise.")
def fog_on_hair(c):
    page(c, FULL, 3.3)
    b = (0.05, 0.05, 13.41, 8.33)
    ground(c, *b, floor=2.0, wall="#DDE8EE", under=GRASS)
    c.path(box(*b, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
    whitecloud(Art(c), [(1.2, 1.7, 1.0), (1.3, 3.2, 1.15), (1.25, 4.9, 1.1), (1.35, 6.5, 1.2), (2.8, 1.6, 0.9), (3.0, 2.9, 1.1), (2.9, 4.5, 1.15), (3.1, 6.1, 1.2),
                        (4.5, 1.5, 0.8), (4.6, 2.9, 0.95), (4.4, 4.3, 0.9), (4.6, 5.7, 0.95), (2.1, 2.4, 1.0), (3.8, 2.3, 0.9), (3.8, 3.6, 0.9), (2.1, 4.0, 1.0), (3.8, 5.2, 0.9), (2.1, 5.6, 1.0), (3.6, 1.9, 0.8), (4.8, 2.2, 0.6)])
    person(c, "grandfather", (6.1, 0.75), 0.86, left=(-1.2, 2.0), right=(1.42, 1.95), look=(1.0, -0.8))
    a = person(c, "mai", (9.55, 0.75), 0.98, left=(-1.62, 2.46), right=(1.5, 2.3), look=(-0.4, 1.0), mood="o")
    for x, y in ((-1.02, 5.3), (-0.98, 4.75), (-0.8, 5.78), (-0.45, 6.02), (-0.1, 6.18), (0.32, 6.08), (0.66, 5.88), (0.95, 5.5), (1.02, 4.95), (0.05, 5.86), (-0.62, 5.68), (0.45, 5.74)):
        a.dot((x, y), 0.085, "#CDEBF8", WATER_EDGE, 0.9)
        a.dot((x - 0.025, y + 0.03), 0.028, "#FFFFFF")

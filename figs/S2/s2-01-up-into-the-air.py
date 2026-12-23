"""S2, Chapter 1, fig:pud-up-into-the-air. A wet floor; dashed arrows show the way of the water into the air. The door is open."""

from _s2 import SKY, Art, away, box, ground, page, person, pool, rim, the_sun
from _s2_01 import grass

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-01-up-into-the-air", size=(FULL, 2.9), kind="drawing",
        alt="A room with a wet place on the floor. Dashed blue arrows go up from the water into the air of the room. On the right a door is open, and one "
            "more arrow goes out to the garden. Mai stands beside the wet place and looks up.")
def up_into_the_air(c):
    page(c, FULL, 2.9)
    y1 = 2.54 * 2.9 - 0.05
    ground(c, 0.05, 0.05, 13.4, y1, floor=2.6)
    a = Art(c)
    a.shape(box(9.6, 2.6, 12.3, 6.95, 0.03), SKY, "#7A4B22", 2.4)
    a.shape(box(9.68, 2.6, 12.22, 3.5, 0.01), "#A9D39A", None)
    grass(a, (10.1, 10.9, 11.8), 3.4)
    the_sun(Art(c, (11.6, 6.15), 0.5))
    a.shape([(12.3, 2.6), (13.1, 2.0), (13.1, 6.6), (12.3, 6.95)], "#DDAE74", "#7A4B22", 1.4)
    a.dot((12.95, 4.2), 0.09, "#F6C34C", "#7A4B22", 1.0)
    person(c, "mai", (1.7, 1.2), 0.68, look=(0.9, 0.9), mood="o")
    pool(Art(c, (6.1, 1.35), 2.7), rim(1.0, [(x, 0.75 * y) for x, y in [(-1.0, 0.02), (-0.78, 0.34), (-0.3, 0.42), (0.12, 0.36), (0.55, 0.45), (0.95, 0.2), (1.0, -0.1), (0.6, -0.36), (0.1, -0.33), (-0.4, -0.43), (-0.85, -0.28)]]))
    for x, y, h in ((4.3, 1.9, 2.3), (5.5, 2.1, 3.2), (6.8, 2.1, 2.6), (8.0, 1.9, 3.3)):
        away(a, (x, y), h)
    q = Art(c, (8.75, 4.6), 1.0, turn=-68)
    away(q, (0, 0), 1.7)

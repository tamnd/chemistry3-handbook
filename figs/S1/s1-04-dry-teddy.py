"""S1, Chapter 4, fig:wet-dry-teddy. Teddy in a real raincoat jumps over a puddle."""

from _s1 import Art, drop, page, person, puddle, shadow, teddy, thing
from _s1_04 import coat, outside, rain

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-04-dry-teddy", size=(FULL, 3.5), kind="story",
        alt="It rains. Teddy wears a yellow raincoat with white buttons. He jumps high over a puddle, with his arms up and a smile. The grandfather and Mai stand beside him under a red umbrella and laugh.")
def dry_teddy(c):
    page(c, FULL, 3.5)
    outside(c, 13.46, 8.89, 2.2)
    rain(c, 0.4, 13.2, 1.6, 8.2, dry=((6.9, 0, 13.3, 8.8), (1.1, 1.6, 6.3, 7.8)))
    puddle(Art(c, (3.7, 1.0)), 2.6)
    shadow(Art(c, (3.7, 1.0)), 1.3)
    hands = ((-2.0, 3.3), (2.0, 3.3))
    t = teddy(c, (3.7, 2.15), 0.98, left=hands[0], right=hands[1], sit=False)
    coat(t, "raincoat", *hands)
    for x, y in ((0.9, 1.7), (1.5, 1.35), (6.0, 1.35), (6.5, 1.75)):
        drop(Art(c), (x, y), 0.13)
    thing(Art(c, (10.1, 3.5), 2.0), "umbrella", "plastic")
    person(c, "grandfather", (8.75, 0.5), 0.66, left=(-1.0, 2.1), right=(1.55, 4.25), look=(-1, -0.1))
    person(c, "mai", (11.6, 0.45), 0.62, left=(-1.0, 2.1), right=(1.0, 2.1), look=(-1, 0))

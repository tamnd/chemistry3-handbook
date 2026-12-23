"""S15, Chapter 10, fig:lit-check-rise. Two drawings for a cloud of ammonia."""

from _s15 import page
from _s15_10 import PLAIN, cloud, room, words

from chb.figlib import FULL, figure


@figure("s15-10-check-rise", size=(0.9 * FULL, 1.65), kind="drawing",
        alt="Two rooms from the side with a small cloud. In drawing A the cloud is under the ceiling. In drawing B it lies on the floor.")
def draw(c):
    page(c, 0.9 * FULL, 1.65)
    for x, name, y, w, h in ((1.3, "A", 3.15, 2.5, 0.75), (6.9, "B", 1.3, 3.2, 0.65)):
        room(c, x, 0.9, 4.0, 2.7)
        cloud(c, x + 2.0, y, w, h, PLAIN)
        words(c, x + 2.0, 0.45, name)

"""S15, Chapter 10, fig:lit-which-gas-rises. Three clouds in a room. The still picture of interactive/which-gas-rises."""

from _s15 import MARK, page
from _s15_10 import AIR, F, HEAVY, LIGHT, MASS, PLAIN, cloud, room, words

from chb.figlib import FULL, figure


@figure("s15-10-which-gas-rises", size=(FULL, 2.1), kind="drawing",
        alt="Three rooms from the side, each with a coloured cloud a moment after the gas came out. Helium, 0.14 of air: the cloud is under the ceiling. Air, 1: it is in the middle. Carbon dioxide, 1.52: it lies wide and flat on the floor.")
def draw(c):
    page(c, FULL, 2.1)
    for x, g, y, w, h, col, way in ((0.2, "He", 3.85, 2.5, 0.8, LIGHT, 1), (4.7, "air", 3.0, 1.5, 1.1, PLAIN, 0), (9.2, "CO2", 1.95, 3.3, 0.7, HEAVY, -1)):
        room(c, x, 1.5, 4.05, 2.95)
        cloud(c, x + 2.02, y, w, h, col)
        if way:
            c.arrow((x + 2.02, 3.0), (x + 2.02, 3.0 + 0.42 * way), color=col, width=1.4)
        words(c, x + 2.02, 1.05, "air" if g == "air" else F[g])
        words(c, x + 2.02, 0.55, "1" if g == "air" else f"{MASS[g] / AIR:.2f}", color=MARK)
    words(c, 6.73, 4.85, "in the first moment", color="mutedtext")

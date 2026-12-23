"""S15, Chapter 10, fig:lit-misconception-large-molecules. The same molecules in contact and as a gas."""

from _s15 import page
from _s15_10 import F, litre, words

from chb.figlib import FULL, figure
from chb.figlib.particles import molecule


@figure("s15-10-misconception-large-molecules", size=(0.95 * FULL, 1.95), kind="particles",
        alt="Two pairs of boxes with equal numbers of molecules. Left, in contact: six molecules of hydrogen fill a small heap and six molecules of carbon dioxide a larger heap. Right, as gases: two equal large boxes, each with six molecules far apart.")
def draw(c):
    page(c, 0.95 * FULL, 1.95)
    for x, g, dx, dy in ((0.5, "H2", 0.62, 0.42), (2.9, "CO2", 0.95, 0.46)):
        for i in range(2):
            for j in range(3):
                molecule(c, (x + 0.4 + dx * i, 1.75 + dy * j), g, r=0.2)
        words(c, x + 0.4 + dx / 2, 1.05, F[g])
    words(c, 2.45, 4.3, "in contact")
    c.segment((5.4, 0.85), (5.4, 4.6), color="muted", width=0.5, dash="dashed")
    for x, g in ((5.8, "H2"), (9.4, "CO2")):
        litre(c, x, 1.4, 2.6, {g: 6}, seed=8, r=0.15, gap=0.2)
        words(c, x + 1.3, 1.05, F[g])
    words(c, 8.9, 4.4, "as a gas: equal volumes")
    words(c, 6.4, 0.4, "wrong about the gaps: in a real gas they are larger still", color="mutedtext")

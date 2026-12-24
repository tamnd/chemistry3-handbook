"""T1, Chapter 8, Section 6. Fresh steam for one pan and for two pans, as bands with widths in proportion."""

from _t1 import ENERGY, page, words
from _t1_08 import MASS, rect
from _t1_numbers import JUICE_CP, STEAM
from _t1_sankey import Bands

from chb.figlib import FULL, figure

H = 2.9
OFF = 769.2
WARM = 1000 * JUICE_CP * 20 / 1000
ONE = (WARM + OFF * STEAM[100][2] / 1000) / (STEAM[120][2] / 1000)
CP40 = JUICE_CP * 40
M1 = (STEAM[60][2] * OFF - CP40 * 1000) / (STEAM[100][2] - CP40 + STEAM[60][2])
M2 = OFF - M1
TWO = (WARM + M1 * STEAM[100][2] / 1000) / (STEAM[120][2] / 1000)
assert (f"{ONE:.1f}", f"{TWO:.1f}", f"{M1:.1f}", f"{M2:.1f}") == ("822.7", "416.1", "372.4", "396.8")


@figure("t1-08-one-pan-or-two", size=(FULL, H), kind="drawing",
        alt="Bands of steam in kilograms. At the top one pan at 100 degrees Celsius: 822.7 kilograms of fresh steam go in, 769.2 kilograms of steam leave. Below two pans at 100 and 60 degrees: 416.1 kilograms of fresh steam go into the first one, its 372.4 kilograms of steam heat the second one, and 396.8 kilograms leave that one. The band of the fresh steam is about half as wide.")
def way(c):
    page(c, FULL, H)
    s = Bands(c, 520.0)

    def one(x, y, t):
        rect(c, x, y - 0.95, x + 1.7, y + 0.95, colour=MASS, width=1.3, fill="white")
        words(c, x + 0.85, y, ["pan", f"{t} °C"])

    y = 5.45
    s.band((2.7, y), (4.3, y), ONE, ENERGY)
    one(4.3, y, 100)
    s.band((6.0, y), (7.6, y), OFF, ENERGY, 0.75)
    words(c, 2.55, y, ["fresh steam", f"{ONE:.1f} kg"], pos="left", colour=ENERGY)
    words(c, 7.75, y, ["steam that leaves", f"{OFF} kg"], pos="right")
    y = 2.35
    s.band((2.7, y), (4.3, y), TWO, ENERGY)
    one(4.3, y, 100)
    s.band((6.0, y), (7.8, y), M1, ENERGY, 0.65)
    words(c, 6.9, y + 0.75, f"{M1:.1f} kg")
    one(7.8, y, 60)
    s.band((9.5, y), (11.1, y), M2, ENERGY, 0.75)
    words(c, 2.55, y, ["fresh steam", f"{TWO:.1f} kg"], pos="left", colour=ENERGY)
    words(c, 11.25, y, ["steam that", "leaves", f"{M2:.1f} kg"], pos="right")
    words(c, 6.73, 0.6, "both give 230.8 kg of syrup from 1000 kg of juice", colour="mutedtext")

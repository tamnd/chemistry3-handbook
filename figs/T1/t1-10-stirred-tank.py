"""T1, Chapter 10, Section 2. Clean water in, and what leaves is as salty as what stays."""

from _t1_10 import FULL, IN, OUT, SALT, arrow, figure, grains, page, rect, stirrer, stream, tank, tap, tint, WATER, words

H = 2.5


@figure("t1-10-stirred-tank", size=(FULL, H), kind="drawing",
        alt="A tank of 100 litres with a stirrer. Dots of salt are spread evenly in the water. Clean water without dots runs in from a tap, 5 litres in a minute. At the right a pipe leaves the tank with 5 litres in a minute, and the dots in it are as dense as in the tank.")
def way(c):
    page(c, FULL, H)
    tank(c, 4.0, 0.6, 8.6, 4.0, 2.9)
    rect(c, 8.6, 0.95, 11.0, 1.45, colour=None, fill=tint(WATER, 0.72))
    c.segment((8.62, 1.45), (11.0, 1.45), width=1.0)
    c.segment((8.62, 0.95), (11.0, 0.95), width=1.0)
    grains(c, (4.15, 0.75, 8.45, 3.35), 56)
    grains(c, (8.75, 1.03, 10.95, 1.37), 6, seed=5)
    stirrer(c, 6.3, 1.3, 4.9, 0.7)
    stream(c, 4.75, 3.5, 4.65, 0.2)
    tap(c, 4.75, 4.65, 0.36)
    arrow(c, [(11.1, 1.2), (12.4, 1.2)], "gone")
    words(c, 3.3, 5.0, ["clean water", "5 L/min"], pos="left", colour=IN)
    words(c, 11.0, 2.35, ["5 L/min, as salty", "as the tank"], colour=OUT)
    words(c, 2.0, 1.9, ["100 L of water", "with 2 kg of salt"], colour=SALT)
    c.segment((3.45, 1.9), (4.3, 1.9), color="muted", width=0.6)

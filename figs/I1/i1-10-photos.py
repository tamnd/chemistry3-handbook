"""I1, Chapter 10: the three photographs. Their records are photos/<name>.yaml."""

from chb.figlib import FULL, figure, photo

COLOURS = "real"   # dark mode of the site keeps them


def put(c, name, width):
    photo.show(c, photo.read(f"photos/{name}"), 2.54 * width * FULL - 0.1, bar=False, credit=False)


@figure("i1-10-yellow-shores", size=(0.75 * FULL, 3.02), kind="photograph",
        alt="A small dark hole in volcanic ground with a rim of bright yellow and orange crystals of sulfur.")
def yellow_shores(c):
    put(c, "vulcano-fumarole-sulfur", 0.75)


@figure("i1-10-vent-in-the-dark", size=(0.5 * FULL, 3.46), kind="photograph",
        alt="A chimney of rock on the dark floor of the sea. Black clouds rise from it, and white tubes with red worms grow beside it.")
def vent(c):
    put(c, "strawberry-fields-vent", 0.5)


@figure("i1-10-problem-volcano-photo", size=(0.75 * FULL, 3.02), kind="photograph",
        alt="A hollow in pale ground. Fine yellow needles of sulfur cover its rim and all the ground before it.")
def needles(c):
    put(c, "krafla-sulfur-needles", 0.75)

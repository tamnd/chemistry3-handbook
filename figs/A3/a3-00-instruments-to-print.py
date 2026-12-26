"""A3, back matter: fourteen cards to print and cut out, for the game of Chapter 14."""

from _a3_14 import INK, METAL, RIGHT, lines, model, page, rect, tint, words
from chb.figlib import FULL, figure

CARDS = (("scale", "a mass", 1, 0, 2), ("coloured light", "one substance", 5, 1, 10), ("glow", "one substance", 8, 1, 10),
         ("flame", "one element", 15, 2, 5), ("plasma", "a list of elements", 40, 3, 4), ("X-ray fluorescence", "elements of a solid", 20, 1, 5),
         ("infrared light", "kind of molecule", 10, 1, 5), ("Raman light", "kind of molecule", 20, 1, 5), ("thin layer", "some, roughly", 4, 1, 40),
         ("gas column", "what can fly", 20, 3, 30), ("liquid column", "what dissolves", 25, 3, 20), ("mass spectrometer", "names and traces", 60, 6, 30),
         ("electrode", "one ion", 3, 1, 5), ("two pans", "how pure a solid is", 20, 3, 40))


@figure("a3-00-instruments-to-print", size=(FULL, 3.55), aspect="auto", kind="drawing",
        alt="Fourteen cards, one for each instrument of the game in Chapter 14. Each card has the number and the name of an instrument, what "
            "it gives, the points to begin, the points for each run and the minutes for a run. A fifteenth field says that all numbers are "
            "a model.")
def instruments_to_print(c):
    page(c, FULL, 3.55)
    wide, high = 3.32, 2.22
    for k, (name, gives, begin, run, minutes) in enumerate(CARDS):
        x, y = 0.07 + wide * (k % 4), 8.95 - high * (k // 4)
        rect(c, x, y - high, x + wide, y, "white", METAL, 0.8, dash="dashed")
        rect(c, x + 0.08, y - 0.58, x + wide - 0.08, y - 0.08, tint(INK, 0.86), None)
        words(c, x + 0.13, y - 0.33, f"{k + 1}  {name}", pos="right")
        words(c, x + 0.16, y - 0.85, gives, RIGHT, "right")
        for j, (a, b) in enumerate(((f"{begin}", "points to begin" if begin != 1 else "point to begin"), (f"{run}", "for each run"), (f"{minutes}", "minutes a run"))):
            words(c, x + 0.62, y - 1.24 - 0.37 * j, a, pos="left")
            words(c, x + 0.76, y - 1.24 - 0.37 * j, b, pos="right")
    lines(c, 10.05, 1.65, ["Cut along the dashed lines.", "All points and minutes", "are a model."])
    model(c, 13.3, 0.3)

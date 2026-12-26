"""A3, Chapter 14: answer crumb."""

from _a3_14 import RIGHT, cross, hook, page, table
from chb.figlib import FULL, figure


@figure("a3-14-answer-crumb", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="A table with four rows. X-ray fluorescence: counts atoms, and carbon and hydrogen are too light for it. Liquid column: "
            "the crumb must be dissolved. Two pans: the crumb melts and is not the same after it. Infrared light: the bonds of the "
            "plastic take up light at their own colours, and it touches only the skin. This row stays.")
def answer_crumb(c):
    page(c, FULL, 1.9)
    y = table(c, 0.2, 4.6, (3.5, 8.6, 0.9), [
        ["X-ray fluorescence", "It counts atoms, and carbon and hydrogen are too light for it.", ""],
        ["liquid column", "The crumb must be dissolved, and then it is gone.", ""],
        ["two pans", "The crumb melts and is not the same after it.", ""],
        ["infrared light", ["The bonds of the plastic take up light at their own places.", "It touches only the skin."], ""]], head=False, first="all", row=0.82, colours={(3, 0): RIGHT, (3, 1): RIGHT})
    for k in range(3):
        cross(c, 12.75, y[k], 0.16)
    hook(c, 12.75, y[3], 0.2)

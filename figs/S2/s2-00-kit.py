"""S2, Front matter, fig:s2-kit. The things for the labs."""

from _s2 import box, clock, sock, spoon, tray
from _s2_00 import INK, Art, dish, fit, grid, small
from _s2_03 import pot
from _s2_08 import scissors
from _s2_09 import pipette
from _s2_can import can

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-00-kit", size=(FULL, 2.7), kind="drawing",
        alt="Twelve cards with a word on each: a dark tray, a clear cup, a flat clear box, a plate, a red sock of wool, two metal spoons, two cans, "
            "white paper, scissors, a pipette, an apple and a clock.")
def kit(c):
    words = ("tray", "cup", "box", "plate", "sock", "spoons", "cans", "paper", "scissors", "pipette", "apple", "clock")


    def spoons(a):
        for x in (0, 1.0):
            spoon(a.sub((x, 0)), "metal")


    def cans(a):
        for x in (0, 1.5):
            can(a.sub((x, 0)))


    def paper(a):
        for d in (0.3, 0.15, 0.0):
            a.shape(box(d, d, 1.6 + d, 2.0 + d, 0.03), "#FFFFFF", INK, 1.2)


    def cutter(a):
        scissors(a.sub(turn=-20))


    draw = {"tray": tray, "cup": lambda a: pot(a, "cup", None), "box": lambda a: pot(a, "box", None), "plate": lambda a: dish(a, 1.3), "sock": sock,
            "spoons": spoons, "cans": cans, "paper": paper, "scissors": cutter, "pipette": lambda a: pipette(a.sub(turn=-25)), "clock": lambda a: clock(a, 3)}
    for (x0, y0, x1, y1), w in zip(grid(c, 12, 6, 2.7, words=words), words, strict=True):
        b = (x0 + 0.28, y0 + 0.95, x1 - 0.28, y1 - 0.25)
        if w == "apple":
            small(c, b, "apple")
        else:
            fit(c, b, draw[w])

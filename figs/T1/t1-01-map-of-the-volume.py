"""T1, Chapter 1. The four parts of the volume as four rounds about one plant."""

from _t1 import ENERGY, GREY, MASS, dotted_box, page, words
from _t1_flowsheet import Sheet

from chb.figlib import FULL, figure

H = 3.3
ROUNDS = ["Part IV, Chapters 11 and 12: all of it at once, with a program, and what it costs",
          "Part III, Chapters 8 to 10: energy, and what changes with time",
          "Part II, Chapters 6 and 7: gases, liquids and their vapour",
          "Part I, Chapters 1 to 5: mass"]


@figure("t1-01-map-of-the-volume", size=(FULL, H), kind="drawing",
        alt="A small plant of three boxes in the middle, with four dotted lines round it, one inside the other. From the inside to the outside they are named: Part I, mass; Part II, gases, liquids and their vapour; Part III, energy and time; Part IV, all of it at once and what it costs.")
def way(c):
    page(c, FULL, H)
    w, h = 2.54 * FULL, 2.54 * H
    for k, name in enumerate(ROUNDS):
        x, lo, hi = 0.12 + 0.75 * k, 0.12 + 0.45 * k, h - 0.12 - 0.85 * k
        dotted_box(c, x, lo, w - x, hi)
        words(c, x + 0.15, hi - 0.4, name, pos="right")
    s = Sheet(c)
    y = 2.95
    for k, x in zip("abc", (4.4, 6.73, 9.06)):
        s.unit(k, x, y, "", w=1.2, h=1.0, colour=MASS)
    s.go(None, (2.75, y), "a")
    s.go(None, "a", "b")
    s.go(None, "b", "c")
    s.go(None, "c", (10.75, y))
    s.go(None, "b", (6.73, 4.4), out="top", kind="gone")
    s.go(None, "c", "a", out="bottom", into="bottom", via=((9.06, 2.0), (4.4, 2.0)), kind="round")
    s.go(None, (4.4, 4.4), "a", into="top", kind="energy")
    words(c, 4.65, 4.2, "heat", pos="right", colour=ENERGY)
    words(c, 9.4, 4.2, "a plant", colour="mutedtext")
    assert GREY

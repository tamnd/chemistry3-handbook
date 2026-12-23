"""S1, Back matter, fig:s1-words-3. Twelve words for what a thing does."""

from _s1_00 import dictionary

from chb.figlib import FULL, figure

COLOURS = "real"
WORDS = ("float", "sink", "pull", "no pull", "squash", "bend", "twist", "stretch", "runny", "grain", "lump", "powder")


@figure("s1-99-words-3", size=(FULL, 3.6), kind="drawing",
        alt="Twelve cards with a picture and a word. Float: an apple at the top of the water. Sink: a stone on the floor of the tub. Pull: a magnet touches a steel can. No pull: "
            "a magnet beside an aluminium can. Squash, bend, twist and stretch: two hands move a towel. Runny: water flat on a tray. Grain: sand under a hand lens. Lump: one "
            "block of sugar. Powder: a white heap.")
def words_3(c):
    dictionary(c, 3.6, WORDS)

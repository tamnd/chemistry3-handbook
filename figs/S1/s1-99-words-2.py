"""S1, Back matter, fig:s1-words-2. Twelve words for what a material is like."""

from _s1_00 import dictionary

from chb.figlib import FULL, figure

COLOURS = "real"
WORDS = ("hard", "soft", "bendy", "stiff", "stretchy", "rough", "smooth", "waterproof", "soak up", "clear", "cloudy", "dark")


@figure("s1-99-words-2", size=(FULL, 3.6), kind="drawing",
        alt="Twelve cards with a picture and a word. Hard: a nail on a stone. Soft: a finger sinks into a cushion. Bendy: a bent paper card. Stiff: a wooden spoon. Stretchy: a "
            "long sock. Rough: bark. Smooth: a tile. Waterproof: Teddy in a raincoat in the rain. Soak up: water in kitchen paper that drips. Clear: a cat behind a window. "
            "Cloudy: the grey shape of a cat. Dark: a window of wood with no cat.")
def words_2(c):
    dictionary(c, 3.6, WORDS)

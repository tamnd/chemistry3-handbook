"""S1, Back matter, fig:s1-words-1. A thing, a material, a clue, and the nine materials."""

from _s1_00 import dictionary
from _s1_02 import NINE

from chb.figlib import FULL, figure

COLOURS = "real"
WORDS = ("thing", "material", "clue", *NINE)


@figure("s1-99-words-1", size=(FULL, 3.6), kind="drawing",
        alt="Twelve cards with a picture and a word. Thing: a finger points at a cup. Material: a piece of wood, of metal and of cloth. Clue: a hand lens over the lines of wood. "
            "Then wood, a spoon; metal, a pan; plastic, a bucket; glass, a drinking glass; pottery, a cup; paper, a book; cloth, a shirt; rubber, a boot; stone, a stone.")
def words_1(c):
    dictionary(c, 3.6, WORDS)

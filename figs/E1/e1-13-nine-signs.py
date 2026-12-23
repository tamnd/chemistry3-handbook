"""E1, Chapter 13, fig:cla-nine-signs. The nine hazard signs, each with a short word of ours."""

from _e1 import page
from _e1_13 import note
from _e1_signs import pictogram

from chb.figlib import FULL, figure

COLOURS = "real"
WORDS = (("GHS01", "explodes"), ("GHS02", "burns"), ("GHS03", "feeds a fire"), ("GHS04", "gas under pressure"), ("GHS05", "destroys skin, metal"),
         ("GHS06", "poisonous"), ("GHS07", "irritates, or harmful"), ("GHS08", "serious harm to health"), ("GHS09", "harms life in water"))


@figure("e1-13-nine-signs", size=(FULL, 3.0), kind="drawing",
        alt="The nine hazard signs in rows of five and four, each a red square on its corner with a black drawing on white: a bomb that bursts, a flame, a flame "
            "over a circle, a gas bottle, a hand and a metal under drops, a skull, an exclamation mark, a person with a star on the chest, a dead tree and a "
            "fish. A word stands under each sign.")
def signs(c):
    page(c, FULL, 3.0)
    for k, (code, words) in enumerate(WORDS):
        x, y = (1.35 + 2.69 * k, 6.35) if k < 5 else (2.0 + 3.15 * (k - 5), 2.45)
        pictogram(c, x, y, 1.12, code)
        head, _, rest = words.partition(", ")
        note(c, x, y - 1.45, ([head + ","] + [rest]) if rest else words, "center")

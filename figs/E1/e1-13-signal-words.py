"""E1, Chapter 13, fig:cla-signal-words. Three invented cleaners: Danger, Warning, and no signal word."""

from _e1 import page
from _e1_13 import BACK_SIDE, CAN, PLUM, note
from _e1_13b import bottle
from _e1_signs import pictogram

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("e1-13-signal-words", size=(FULL, 2.75), kind="drawing",
        alt="Three bottles with the word example. The drain cleaner has the sign with the hand and the metal and the word Danger. The bathroom cleaner has the "
            "exclamation mark and the word Warning. The dish liquid has no sign and no signal word.")
def words(c):
    page(c, FULL, 2.75)
    for k, (name, code, word, colour, says) in enumerate((("drain cleaner", "GHS05", "Danger", PLUM, "the stronger word"),
                                                          ("bathroom cleaner", "GHS07", "Warning", CAN, "the weaker word"),
                                                          ("dish liquid", None, "", BACK_SIDE, "no word was needed"))):
        x = 0.6 + 4.35 * k
        bottle(c, x, 0.95, 3.6, 4.75, colour, [name], top=5.3)
        if code:
            pictogram(c, x + 1.8, 3.6, 1.15, code)
            c.label((x + 1.8, 1.95), r"\textbf{" + word + "}", pos="center", gap=0, math=False, size="large")
        else:
            note(c, x + 1.8, 3.6, ["no sign,", "no signal word"], "center", "mutedtext", step=0.5)
        note(c, x + 1.8, 0.4, says, "center", colour)

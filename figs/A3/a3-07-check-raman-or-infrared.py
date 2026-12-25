"""A3, Chapter 7, fig:ift-check-raman. Three samples and two ways."""

from _a3_07 import BEAM, GREEN, page, say
from chb.figlib import FULL, figure


@figure("a3-07-check-raman-or-infrared", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="A table with three samples and empty boxes for infrared and Raman: a salt dissolved in much water; carbon dioxide in the air of a room, a few hundred in a million; a powder in a closed bottle of clear glass.")
def check_raman_or_infrared(c):
    page(c, FULL, 1.9)
    say(c, 0.2, 4.45, "the sample", pos="right", hue="muted")
    say(c, 9.9, 4.45, "infrared", hue=BEAM)
    say(c, 12.1, 4.45, "Raman", hue=GREEN)
    c.segment((0.1, 4.05), (13.35, 4.05), width=1.1)
    for k, words in enumerate(("a salt, dissolved in much water", "carbon dioxide in the air of a room", "a powder in a closed bottle of clear glass")):
        y = 3.4 - 1.2 * k
        say(c, 0.2, y, f"{k + 1}", pos="right", bold=True)
        say(c, 0.75, y, words, pos="right")
        for x in (9.9, 12.1):
            c.rounded_rect(x - 0.35, y - 0.35, x + 0.35, y + 0.35, 0.06, color="muted", width=1.1, fill="white")
        c.segment((0.1, y - 0.6), (13.35, y - 0.6), color="light", width=0.8)

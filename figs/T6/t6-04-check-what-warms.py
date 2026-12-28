"""T6, Chapter 4, section 1, check question. Four changes, and the reader says what each does to the rise."""

# names
from _t6 import BACK, GREY, MADE, MAIN, page, tint, words

from chb.figlib import FULL, figure
# end

H = 2.45
ROWS = (("1", "the same A in twice as much solvent", "?"), ("2", "twice as much A in the same solvent", "?"), ("3", "twice the flow of the same feed", "?"), ("4", "a vessel twice as large, still $X = 1$", "?"))


@figure("t6-04-check-what-warms", size=(FULL, H), kind="drawing",
        alt="A table with four changes and an empty column for the rise of temperature. One: the same A in twice as much solvent. Two: twice as much A in the same solvent. Three: twice the flow of the same feed. Four: a vessel twice as large, with all of A reacted as before.")
def way(c):
    page(c, FULL, H)
    words(c, 1.6, 5.75, "what somebody changes", pos="right", colour="mutedtext")
    words(c, 11.4, 5.75, "the rise is now", colour="mutedtext")
    for k, (n, text, q) in enumerate(ROWS):
        y = 4.75 - 1.15 * k
        c.rounded_rect(0.3, y - 0.45, 13.1, y + 0.45, 0.12, color=GREY, width=0.8, fill=tint(GREY, 0.95), layer=BACK)
        words(c, 0.8, y, n)
        words(c, 1.6, y, text, pos="right")
        c.rounded_rect(10.2, y - 0.32, 12.6, y + 0.32, 0.08, color=MADE, width=1.0, fill="#ffffff", layer=MAIN)
        words(c, 11.4, y, q, colour=MADE)

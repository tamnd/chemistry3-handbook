"""O2, Chapter 1, fig:mov-notes. The table for the lab with the four cups, with one row that we made up."""

from _o2 import page
from _o2_01 import say

from chb.figlib import FULL, figure

H = 2.35
COLUMNS = ((0.05, "cup"), (1.35, "three words for the smell"), (6.35, "which food?"), (9.05, "its card, C=O in red"))


@figure("o2-01-notes-of-a-spice", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table with the columns cup, three words for the smell, which food, and its card with C=O in red. The first row is an example: cup X, the words green, wet, like a lawn, the guess fresh grass, and a small card. The rows 1 to 4 are empty.")
def notes(c):
    page(c, FULL, H)
    top, row = 5.6, 0.9
    c.polygon([(0.05, top - 2 * row), (13.4, top - 2 * row), (13.4, top - row), (0.05, top - row)], color=None, fill="#F1F2F4")
    for x, words in COLUMNS:
        say(c, x + 0.2, top - row / 2, r"\textbf{" + words + "}", pos="right")
    for k in range(7):
        c.segment((0.05, top - k * row), (13.4, top - k * row), color="ink" if k < 2 else "light", width=0.8)
    for x in (1.35, 6.35, 9.05):
        c.segment((x, top), (x, top - 6 * row), color="light", width=0.8)
    y = top - 1.5 * row
    for x, words in zip((0.05, 1.35, 6.35, 9.05), ("X", "green, wet, like a lawn", "fresh grass", "an example, made up"), strict=True):
        say(c, x + 0.2, y, r"\textit{" + words + "}", "mutedtext", "right")
    for k in range(4):
        say(c, 0.25, top - (2.5 + k) * row, str(k + 1), pos="right")

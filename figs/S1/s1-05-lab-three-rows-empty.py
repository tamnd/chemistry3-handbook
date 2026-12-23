"""S1, Chapter 5, fig:clr-your-table. The table of the lab with six rows and no marks."""

from _s1 import INK, STRUT, WORD, Art, box, page
from _s1_05 import picture, sheet

from chb.figlib import FULL, figure

COLOURS = "real"
ROWS = ("baking paper", "kitchen paper", "writing paper", "cotton", "card", "plastic")


@figure("s1-05-lab-three-rows-empty", size=(FULL, 3.5), kind="drawing",
        alt="An empty table. Its six rows are baking paper, kitchen paper, writing paper, cotton, card and plastic. Its three columns are clear, cloudy and dark, each with a small picture of a cat: bright, pale, and none.")
def lab_three_rows_empty(c):
    page(c, FULL, 3.5)
    a = Art(c)
    a.shape(box(0.05, 0.05, 13.41, 8.84, 0.15), "#FFFFFF", "#8A7350", 1.4)
    for k, (kind, word) in enumerate((("plastic", "clear"), ("baking", "cloudy"), ("card", "dark"))):
        x = 5.0 + 2.8 * k
        a.stroke([(x, 0.05), (x, 8.84)], "#8A7350", 1.2, soft=False)
        picture(Art(c, (x + 1.4, 7.1), 0.42))
        sheet(Art(c, (x + 1.4, 7.1), 0.42), kind, 3.0, 3.5)
        a.word((x + 1.4, 6.65), word)
    for k, word in enumerate(ROWS):
        y = 6.25 - 1.03 * k
        a.stroke([(0.05, y), (13.41, y)], "#8A7350", 1.2, soft=False)
        c.text((0.4, y - 0.52), STRUT + word, size=WORD, color=INK, pos="right", gap=0)

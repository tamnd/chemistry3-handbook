"""P3, Chapter 1, fig:zer-opening. A steel spoon, a wooden spoon and a paper towel on one table, and three words of the hand."""

from _p3 import STRUT, page, tint
from _p3_01 import PAPER, STEEL, WOOD, spoon

from chb.figlib import FULL, figure

W, H = FULL, 2.3
COLOURS = "real"


@figure("p3-01-opening-three-on-a-table", size=(W, H), kind="story",
        alt="A table from above with a steel spoon, a wooden spoon and a folded paper towel. Over each stands what the hand says: cold, neutral, almost warm. Under all three stands one line: "
            "one night in one room of 20 degrees Celsius.")
def opening(c):
    page(c, W, H)
    c.rounded_rect(0.3, 0.95, 13.16, 4.75, 0.2, color="#8B6B4A", width=1.2, fill=tint("#C8A27A", 0.72))
    spoon(c, 1.5, 2.55, 3.1, STEEL, turn=8)
    spoon(c, 5.75, 2.55, 3.1, WOOD, turn=8)
    x, y = 9.75, 1.85
    for k in (0, 1, 2):
        d = 0.1 * k
        c.polygon([(x + d, y + d), (x + 2.5 + d, y + d), (x + 2.5 + d, y + 1.6 + d), (x + d, y + 1.6 + d)], fill="white", color=PAPER, width=0.8)
    for i in range(1, 8):
        for j in range(1, 5):
            c.circle((x + 0.2 + 0.3125 * i, y + 0.2 + 0.32 * j), 0.022, color=None, fill=PAPER, n=8)
    for x0, words in ((2.75, "cold"), (6.95, "neither"), (11.1, "almost warm")):
        c.text((x0, 4.25), STRUT + "“" + words + "”")
    c.text((6.73, 0.45), STRUT + "One night in one room of 20 °C. Three things, three words of the hand.", color="mutedtext")
    c.text((2.95, 1.45), STRUT + "steel")
    c.text((7.2, 1.45), STRUT + "wood")
    c.text((11.1, 1.45), STRUT + "paper")

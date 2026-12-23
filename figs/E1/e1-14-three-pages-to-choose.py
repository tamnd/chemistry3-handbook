"""E1, Chapter 14, fig:day-three-pages. Three starts: the water, the pack, the cups."""

from _e1 import page
from _e1_14 import CLEAR, box, cup, say

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("e1-14-three-pages-to-choose", size=(FULL, 2.2), kind="drawing",
        alt="Three cards. The water, a glass: how much calcium in a day? Start with the report of the water company. The pack, a closed box: what is each word for? Start "
            "with three words of the list. The cups, a mug, a can and a bar: how much caffeine in a day? Start with the size of each cup.")
def three_pages(c):
    page(c, FULL, 2.2)
    cards = (("The water", "How much calcium", "in one day?", "First: the report of", "the water company"), ("The pack", "What is each", "word for?", "First: three words", "of the list"),
             ("The cups", "How much caffeine", "in one day?", "First: the size", "of each cup"))
    for k, (name, q1, q2, a1, a2) in enumerate(cards):
        x = 2.2 + 4.53 * k
        box(c, x - 2.1, 0.1, x + 2.1, 5.45, fill="#F8FAFC", width=0.9)
        say(c, x, 5.05, name)
        for y, words, colour in ((2.65, q1, "ink"), (2.2, q2, "ink"), (1.1, a1, "muted"), (0.65, a2, "muted")):
            say(c, x, y, words, colour)
        c.segment((x - 1.7, 1.65), (x + 1.7, 1.65), color="muted", width=0.6)
    cup(c, 2.2, 3.15, 1.1, 1.5, 0.75, CLEAR)
    x = 6.73
    box(c, x - 0.55, 3.15, x + 0.55, 4.65, fill="#CDE5DF")
    c.segment((x - 0.55, 4.35), (x + 0.55, 4.35), color="ink", width=0.7)
    for y in (4.0, 3.75, 3.5):
        c.segment((x - 0.35, y), (x + 0.35, y), color="muted", width=1.0)
    x = 11.26
    c.path([(x - 1.5, 4.3), (x - 1.5, 3.25), (x - 1.4, 3.15), (x - 0.8, 3.15), (x - 0.7, 3.25), (x - 0.7, 4.3)], closed=True, color="ink", width=1.0, fill="#7A4A2A")
    c.path([(x - 0.7, 4.05), (x - 0.42, 4.0), (x - 0.42, 3.5), (x - 0.7, 3.45)], color="ink", width=1.3)
    c.rounded_rect(x - 0.15, 3.15, x + 0.45, 4.5, 0.1, color="ink", width=1.0, fill="#C9CED6")
    box(c, x + 0.75, 3.15, x + 1.35, 4.3, fill="#6B3E1F")
    for y in (3.53, 3.92):
        c.segment((x + 0.75, y), (x + 1.35, y), color="white", width=0.7)
    c.segment((x + 1.05, 3.15), (x + 1.05, 4.3), color="white", width=0.7)

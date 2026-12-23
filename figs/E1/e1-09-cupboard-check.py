"""E1, Chapter 9, fig:scl-cupboard-check. Eight questions for the cupboard, with every bottle closed."""

from _e1 import page
from _e1_09 import BAD, GOOD, IRON, STONE, quad
from _e1_09b import bottle

from chb.figlib import FILL, FULL, MAIN, MARK, figure, tint

QUESTIONS = ("Is it in its first bottle?", "Can you read its label?", "Which word: Warning or Danger?", "Which pictures in red diamonds?",
             "What does it say about others?", "Does bleach stand by itself?", "Is there a lock on the door?", "Does anybody still use it?")


def number(c, p, n):
    c.circle(p, 0.26, color=GOOD, width=1.0, fill="white", layer=MARK)
    c.label(p, str(n), pos="center", math=False)


@figure("e1-09-cupboard-check", size=(FULL, 2.9), kind="drawing",
        alt="Left an open cupboard with closed bottles on two boards and a lock on its door. Bleach stands in a box of its own. Numbers from 1 to 8 "
            "lead to eight questions at the right: first bottle, readable label, signal word, pictures in red diamonds, the line about "
            "other products, bleach by itself, a lock, and whether anybody still uses it.")
def check(c):
    page(c, FULL, 2.9)
    quad(c, 0.4, 0.3, 5.0, 7.0, color=IRON, width=2.2)
    c.segment((0.4, 3.6), (5.0, 3.6), color=IRON, width=1.6)
    c.path([(5.0, 7.0), (6.3, 6.5), (6.3, 0.0), (5.0, 0.3)], closed=True, color=IRON, width=1.6, fill=tint(IRON, 0.92), layer=FILL)
    bottle(c, 0.7, 0.35, 1.0, 2.2, IRON, "a", lock=True)
    bottle(c, 2.05, 0.35, 1.0, 1.9, STONE, "b", lock=True)
    bottle(c, 3.5, 0.35, 1.0, 2.2, GOOD, "c")
    quad(c, 0.85, 3.65, 2.6, 6.5, color=BAD, width=1.2, dash="dashed")
    bottle(c, 1.2, 3.7, 1.05, 2.3, BAD, "bleach", lock=True)
    bottle(c, 3.4, 3.7, 1.0, 2.0, IRON, "d")
    c.path([(3.9, 4.12), (4.12, 4.4), (3.9, 4.68), (3.68, 4.4)], closed=True, color=BAD, width=1.0, fill="white", layer=MAIN)
    c.rounded_rect(5.95, 3.1, 6.6, 3.7, 0.07, color=GOOD, width=1.4, fill=tint(GOOD, 0.6), layer=MAIN)
    c.path([(6.08, 3.7), (6.08, 3.95), (6.2, 4.12), (6.35, 4.12), (6.47, 3.95), (6.47, 3.7)], color=GOOD, width=2.0, layer=MAIN)
    for n, p in enumerate(((0.75, 2.75), (1.2, 1.55), (2.55, 1.6), (4.6, 4.75), (4.0, 1.55), (2.65, 6.45), (6.3, 2.75), (4.35, 2.75)), 1):
        number(c, p, n)
    for n, words in enumerate(QUESTIONS, 1):
        y = 7.35 - 0.86 * n
        number(c, (7.4, y), n)
        c.text((7.65, y), words, pos="right")

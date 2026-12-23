"""E1, Chapter 14, the figure of exr:day-four-on-paper. Six questions about a home."""

from _e1 import page
from _e1_14 import box, say

from chb.figlib import FULL, figure

CARDS = (("A", "How much water does a", "slice of bread lose on", "the table in one day?"), ("B", "How many drops of bleach", "does a stain need until", "it is white?"),
         ("C", "At which temperature", "does the full spray can", "burst?"), ("D", "How many litres run", "through the shower", "in one minute?"),
         ("E", "How many days sooner", "does the cut on my knee", "close with this cream?"), ("F", "What is the powder in", "the glass jar that has", "no label?"))


@figure("e1-14-problem-three-questions", size=(FULL, 1.95), kind="drawing",
        alt="Six cards with questions. A: how much water does a slice of bread lose in one day? B: how many drops of bleach until a stain is white? C: at which temperature does a spray can burst? D: how many "
            "litres run through the shower in a minute? E: how many days sooner does the cut on my knee close with this cream? F: what is the powder in the jar with no label?")
def questions(c):
    page(c, FULL, 1.95)
    for n, (letter, *lines) in enumerate(CARDS):
        x, y = 0.1 + 4.48 * (n % 3), 2.52 - 2.45 * (n // 3)
        box(c, x, y, x + 4.3, y + 2.3, fill="#F8FAFC", width=0.8)
        c.circle((x + 0.35, y + 1.95), 0.23, color=None, fill="#1E3A5F")
        say(c, x + 0.35, y + 1.95, letter, "white")
        for k, words in enumerate(lines):
            say(c, x + 0.2, y + 1.38 - 0.46 * k, words, pos="right")

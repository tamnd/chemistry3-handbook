"""A2, Chapter 1, fig:clu-who-knows. Five questions from people with a file, and an empty field for the sign of the witness."""

from _a2 import GREY, page, sign, tint
from _a2_01 import words

from chb.figlib import FULL, figure

H = 2.45
ASK = ("How heavy is one molecule?", "Is there a C=O?", "How many kinds of carbon are there?", "What is its name?", "Which hydrogen atoms are neighbours?")


@figure("a2-01-check-who-knows", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Five questions, each with an empty field beside it. How heavy is one molecule? Is there a C=O? How many kinds of carbon are there? What is its name? Which hydrogen "
            "atoms are neighbours? At the right side are the signs of the four witnesses: mass, infrared, carbon, proton.")
def who_knows(c):
    page(c, FULL, H)
    for k, t in enumerate(ASK):
        y = 5.55 - 1.18 * k
        c.rounded_rect(0.1, y - 0.42, 7.6, y + 0.42, 0.2, color=GREY, width=0.9, fill=tint(GREY, 0.93))
        words(c, 0.4, y, f"{k + 1}.  {t}", pos="right")
        c.segment((7.7, y), (8.35, y), color="muted", width=0.8, dash="dotted")
        c.rounded_rect(8.45, y - 0.42, 9.45, y + 0.42, 0.08, color="ink", width=1.0, fill="white")
    c.rounded_rect(10.4, 1.1, 13.3, 5.6, 0.12, color=GREY, width=0.8, fill="white")
    for k, (who, name) in enumerate((("mass", "mass"), ("infrared", "infrared"), ("carbon", "carbon"), ("proton", "proton"))):
        sign(c, who, 10.95, 5.0 - 1.1 * k, 0.24)
        words(c, 11.4, 5.0 - 1.1 * k, name, pos="right")

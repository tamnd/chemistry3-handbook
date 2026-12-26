"""A3, Chapter 14: wish and question."""

from _a3_14 import ANALYTE, bubble, lines, page, person, tint, words
from _a3_ideas import box
from chb.figlib import FULL, figure


@figure("a3-14-wish-and-question", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="On the left a person says: Is this tea good? An arrow leads to a box with the words ask back. From it five arrows lead "
            "to five cards: what, how much, how sure, how many and how soon, each with an answer for the tea.")
def wish_and_question(c):
    page(c, FULL, 2.6)
    person(c, 1.6, 0.9, "#0F6868", 1.1)
    bubble(c, 0.2, 4.0, 3.5, 5.2, (1.6, 3.2), "#0F6868")
    lines(c, 1.85, 4.81, ["Is this", "tea good?"])
    box(c, 5.1, 3.3, 2.0, 0.9, "ask back", colour="#A16207", strong=True)
    c.arrow((2.6, 3.3), (4.05, 3.3), color="ink", width=1.2)
    for k, (t, u) in enumerate((("What?", "caffeine, in this cup"), ("How much?", "about 100 mg/L"), ("How sure?", "± 10 %"), ("How many?", "one cup"), ("How soon?", "this afternoon"))):
        y = 5.9 - 1.3 * k
        c.rounded_rect(7.6, y - 0.5, 13.2, y + 0.5, 0.12, color=ANALYTE, width=0.9, fill=tint(ANALYTE, 0.93))
        words(c, 7.8, y, t, ANALYTE, "right")
        words(c, 9.75, y, u, pos="right")
        c.arrow((6.2, 3.3 + 0.12 * (2 - k)), (7.5, y), color="ink", width=0.9)

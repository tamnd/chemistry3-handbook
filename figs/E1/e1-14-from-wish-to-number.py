"""E1, Chapter 14, fig:day-wish-to-number. Five steps from a wish to a question with a unit."""

from _e1 import page
from _e1_14 import GOOD, say
from _e1_ideas import box, link

from chb.figlib import FULL, figure

STEPS = (("Is it good?", "good for what?"), ("Is it good for its vitamin C?", "how good is good?"), ("Does it have much vitamin C?", "in the glass or in the carton?"),
         ("How much is in 100 mL?", "of which juice, and when?"), ("How many mg of vitamin C are in 100 mL of the juice", ""))


@figure("e1-14-from-wish-to-number", size=(FULL, 3.0), kind="map",
        alt="Five boxes on a stair that goes down. Is it good? Is it good for its vitamin C? Does it have much vitamin C? How much is in 100 mL? At the bottom: "
            "how many milligrams of vitamin C are in 100 mL of the juice of this orange, pressed today? Beside each step stands the question that somebody asks back.")
def from_wish_to_number(c):
    page(c, FULL, 3.0)
    last = None
    for k, (q, back) in enumerate(STEPS[:4]):
        x, y = 2.75 + 0.75 * k, 7.0 - 1.42 * k
        b = box(c, x, y, 5.0, 0.8, q)
        if last:
            link(c, last, b)
        say(c, x + 2.75, y - 0.05, back, "#1D4ED8", pos="right")
        last = b
    b = box(c, 7.4, 1.05, 10.6, 1.3, ["How many milligrams of vitamin C are in 100 mL", "of the juice of this orange, pressed today?"], GOOD, strong=True)
    link(c, last, (5.75, 1.05, 7.0, 1.3))

"""E1, Chapter 12, fig:pil-whom. From a question to the place that answers it."""

from _e1 import page
from _e1_ideas import box, link

from chb.figlib import FULL, figure

G, R = "#0F6868", "#BE123C"
ROWS = (("What is in it? How is it taken, and how is it kept?", "the leaflet", "at home", G),
        ("Do these go together? May this one be broken?", "the pharmacy", "bring all packs", G),
        ("What is wrong with me? Do I need this at all?", "the doctor", "who knows you", G),
        ("Too much? The same twice? Has a child swallowed one?", "the poison centre", "now", R),
        ("Hard to wake, or hard to breathe?", "the emergency number", "now", R))


@figure("e1-12-whom-to-ask", size=(FULL, 2.55), kind="drawing",
        alt="Five questions with an arrow to a place each. What is in it: the leaflet. Do these go together: the pharmacy. What is wrong with me: the doctor. Too much, the same twice, or a child "
            "swallowed one: the poison centre, now. Hard to wake or hard to breathe: the emergency number, now.")
def whom(c):
    page(c, FULL, 2.55)
    for k, (q, who, how, col) in enumerate(ROWS):
        y = 5.85 - 1.25 * k + (0 if k < 3 else -0.1)
        a = box(c, 4.2, y, 8.1, 0.8, q)
        b = box(c, 11.25, y, 4.0, 1.05, [who, how], col, strong=k > 2)
        link(c, a, b, colour=col)

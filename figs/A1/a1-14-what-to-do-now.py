"""A1, Chapter 14, fig:qua-what-now. What to do with a point outside, as a way with one question."""

from _a1_14 import GREY, LIMIT, PRODUCT, RIGHT, TITRANT, page, words
from _a1_ideas import box, link

from chb.figlib import FULL, figure


@figure("a1-14-what-to-do-now", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Boxes with arrows. A point outside leads to stop: no result leaves the house. Then look for a slip and for what is new. Then repeat with a fresh control bottle. If it lies inside and the slip is "
            "found, go on. If it lies outside, the method has changed: look for the cause. Both ways end at: write; the point stays on the chart.")
def now(c):
    page(c, FULL, 2.6)
    a = box(c, 1.75, 5.55, 3.1, 1.2, ["a point", "outside"], colour=LIMIT, strong=True)
    b = box(c, 6.6, 5.55, 3.6, 1.2, [r"\textbf{Stop.} No result", "leaves the house."], colour=GREY)
    d = box(c, 11.45, 5.55, 3.6, 1.2, [r"\textbf{Look.} A slip?", "What is new?"], colour=GREY)
    e = box(c, 11.45, 3.2, 3.6, 1.2, [r"\textbf{Repeat} with a", "fresh control bottle."], colour=GREY)
    g = box(c, 6.6, 3.7, 3.6, 0.8, "inside, slip found: go on", colour=RIGHT)
    h = box(c, 6.6, 2.35, 3.6, 0.8, "outside: find the cause", colour=TITRANT)
    w = box(c, 1.75, 3.0, 3.1, 1.6, [r"\textbf{Write.}", "The point stays,", "with its story."], colour=PRODUCT, strong=True)
    for p, q in ((a, b), (b, d), (d, e), (e, g), (e, h), (g, w), (h, w)):
        link(c, p, q)
    words(c, (6.6, 0.85), "Never: measure once more, get a good value, and say nothing.", colour=LIMIT)
    c.segment((1.0, 1.3), (12.2, 1.3), color="light", width=0.8)

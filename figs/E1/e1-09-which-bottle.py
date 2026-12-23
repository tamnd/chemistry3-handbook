"""E1, Chapter 9, fig:scl-which-bottle. Three questions before a bottle is opened. Still twin of interactive/stain-finder."""

from _e1 import page
from _e1_09 import BAD, GOOD
from _e1_ideas import box, link, question

from chb.figlib import FULL, figure

KINDS = (("stone", "an acid"), ("rust", "a chelator"), ("fat", "a surfactant"), ("colour", "a bleach"), ("germs", "clean first"))


@figure("e1-09-which-bottle", size=(FULL, 3.4), kind="graph",
        alt="A tree with three questions. First: what kind of dirt is it? Five boxes follow, stone with an acid, rust with a chelator, fat with a "
            "surfactant, colour with a bleach, germs with the words clean first. Second: what is under it? Third: what does the label say? Each "
            "question has a way out at the right. At the end stands: one product, then rinse.")
def tree(c):
    page(c, FULL, 3.4)
    x, wide, out = 4.45, 5.2, 11.3
    one = question(c, x, 8.0, wide, 0.8, "1. What kind of dirt is it?")
    two = question(c, x, 4.35, wide, 0.8, "2. What is under it?")
    three = question(c, x, 2.5, wide, 0.8, "3. What does the label say?")
    for k, (dirt, bottle) in enumerate(KINDS):
        b = box(c, 0.98 + 1.8 * k - 0.05, 6.15, 1.72, 1.05, [dirt, bottle], strong=False)
        link(c, one, b)
        link(c, b, two)
    link(c, two, three)
    end = box(c, x, 0.65, wide, 0.85, "One product. Then rinse.", GOOD, strong=True)
    link(c, three, end)
    for q, y, words, colour in ((one, 8.0, ["You do not know:", "water, dish soap, a cloth"], GOOD), (two, 4.35, ["Marble, shell, cracked", "enamel: no acid"], BAD),
                        (three, 2.5, ["No label, or no gloves", "at hand: not today"], BAD)):
        link(c, q, box(c, out, y, 4.1, 1.05, words, colour))

"""A2, Chapter 14, fig:cld-summary. The seven steps of this chapter and the five tests of Chapter 13 on one card."""

from _a2 import CARBON, WRONG, page, tint
from _a2_14 import words

from chb.figlib import FULL, figure

H = 3.2


@figure("a2-14-summary-card", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A card in two halves. On the left the seven steps: mass and formula, rings and double bonds, groups, carbon count, proton pieces, joints, "
            "test. On the right the five tests: a suspect outside the list, a line that nothing explains, a new experiment foretold, a wider error, "
            "another reader.")
def summary_card(c):
    page(c, FULL, H)
    c.path([(0.1, 0.1), (13.36, 0.1), (13.36, 8.02), (0.1, 8.02), (0.1, 0.1)], color="ink", width=0.9, dash="dashed")
    c.segment((6.95, 0.3), (6.95, 7.85), color="ink", width=0.7, dash="dotted")
    left = (("Mass and formula", "which atoms?"), ("Rings, double bonds", "how much may you spend?"), ("Groups", "and what is absent?"), ("Carbon count", "is one hidden?"),
            ("Proton pieces", "who has neighbours?"), ("Joints", "all the ways that are left"), ("Test", "what does it not explain?"))
    right = (("Outside the list", "one more suspect, please"), ("The odd line", "which line has no atom?"), ("Foretell", "write it down, then measure"), ("A wider error", "does the verdict stand?"),
             ("Another reader", "what do you see?"))
    for x, ink, title, rows, step in ((0.35, CARBON, "Seven steps", left, 0.98), (7.2, WRONG, "Five tests", right, 1.37)):
        c.rounded_rect(x, 7.25, x + 6.3 - (0.0 if x > 1 else 0.05), 7.82, 0.06, color=ink, width=1.0, fill=tint(ink, 0.8))
        words(c, x + 3.1, 7.53, title)
        for k, (name, ask) in enumerate(rows):
            y = 6.98 - step * (k + 0.5)
            c.circle((x + 0.35, y), 0.28, color=ink, fill=tint(ink, 0.85), width=1.0)
            words(c, x + 0.35, y, str(k + 1), ink)
            words(c, x + 0.85, y + 0.21, name, pos="right")
            words(c, x + 0.85, y - 0.21, ask, "mutedtext", pos="right")

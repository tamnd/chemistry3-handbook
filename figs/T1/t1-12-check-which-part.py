"""T1, Chapter 12, Section 1, question 1: which part of the tonne has grown? A the gas, B the plant, C the people. The numbers are ours."""

from _t1 import page
from _t1_12 import GAS, PARTS, PEOPLE, PLANT, stack, words

from chb.figlib import FULL, figure

H = 3.1


@figure("t1-12-check-which-part", size=(FULL, H), kind="graph",
        alt="Four stacked bars with the parts plant, people and gas from the bottom to the top. The first bar is the tonne before, with 368 dollars. In bar A the top part is larger, in bar B the bottom part, and in bar C the middle part.")
def way(c):
    page(c, FULL, H)
    y0, per_cm = 0.95, 112
    grown = {"before": None, "A": ("gas", 330), "B": ("plant", 330), "C": ("people", 175)}
    for k, (name, change) in enumerate(grown.items()):
        x = 3.0 + 2.75 * k + (0.35 if k else 0)
        parts = dict(PARTS)
        if change:
            parts[change[0]] = change[1]
        top = stack(c, x, y0, 1.6, per_cm, [(parts["plant"], PLANT, ""), (parts["people"], PEOPLE, ""), (parts["gas"], GAS, "")])
        words(c, x, top + 0.3, f"{sum(parts.values()):.0f}")
        words(c, x, 0.5, name)
    c.segment((1.9, y0), (13.0, y0), width=1.0)
    a, b = PARTS["plant"] / per_cm, (PARTS["plant"] + PARTS["people"]) / per_cm
    for y, name, col in ((y0 + a / 2, "plant", PLANT), (y0 + (a + b) / 2, "people", PEOPLE), (y0 + b + 0.6, "gas", GAS)):
        words(c, 1.95, y, name, pos="left", colour=col)
    words(c, 0.4, 7.45, "dollars for a tonne", pos="right", colour="mutedtext")

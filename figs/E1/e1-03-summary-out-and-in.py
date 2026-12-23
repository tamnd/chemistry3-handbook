"""E1, Chapter 3, fig:tee-summary. What takes the mineral out, what brings it in, and what a person can change."""

from _e1 import page
from _e1_03 import ACID, ENAMEL, FLUORIDE, STRUT
from _e1_ideas import box

from chb.figlib import FULL, figure


@figure("e1-03-summary-out-and-in", size=(FULL, 2.75), kind="map",
        alt="In the middle a box: the mineral of the tooth. An arrow goes out of it to the left, for acid from bacteria and acid from drinks. An arrow comes in from the right, for "
            "saliva, time without sugar, and fluoride. Below stand the things a person can change: how often, brush, spit, water.")
def summary(c):
    page(c, FULL, 2.75)
    box(c, 6.73, 5.2, 3.1, 1.3, ["mineral", "of the tooth"], ENAMEL, strong=True)
    c.text((2.1, 6.55), STRUT + "out", color=ACID, size="Large")
    c.text((11.36, 6.55), STRUT + "in", color=FLUORIDE, size="Large")
    for k, t in enumerate(("acid from bacteria", "acid from drinks")):
        box(c, 2.1, 5.65 - 0.95 * k, 3.5, 0.72, [t], ACID)
    for k, t in enumerate(("calcium in saliva", "time without sugar", "a little fluoride")):
        box(c, 11.36, 5.85 - 0.82 * k, 3.5, 0.68, [t], FLUORIDE)
    c.arrow((5.1, 5.2), (3.95, 5.2), color=ACID, width=2.4)
    c.arrow((9.55, 5.2), (8.35, 5.2), color=FLUORIDE, width=2.4)
    c.segment((0.3, 3.15), (13.15, 3.15), color="light", width=0.8)
    c.text((6.73, 2.75), STRUT + "what you can change", color="mutedtext")
    for x, a, b in ((1.75, "sugar", "fewer times a day"), (5.07, "the brush", "the film goes"), (8.39, "spit out", "and do not rinse"), (11.7, "for thirst", "water")):
        box(c, x, 1.45, 3.1, 1.25, [a, b], "#0F6868", strong=False)

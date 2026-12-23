"""E1, Chapter 9, fig:scl-summary-map. Five kinds of dirt, five kinds of cleaner, one at a time."""

from _e1 import page
from _e1_09 import BAD, GOOD, STONE
from _e1_ideas import box, link

from chb.figlib import FULL, figure

LANES = (("stone", "an acid", "takes the", "carbonate"), ("rust", "a chelator", "holds the", "iron"), ("fat", "a surfactant", "carries the", "fat away"),
         ("colour", "a bleach", "changes the", "dye"), ("germs", "a disinfectant", "after clean", "and rinse"))


@figure("e1-09-summary-kind-not-strength", size=(FULL, 2.9), kind="graph",
        alt="Five lanes. Stone goes to an acid, which takes the carbonate. Rust goes to a chelator, which holds the iron. Fat goes to a surfactant, which "
            "carries the fat away. Colour goes to a bleach, which changes the dye. Germs go to a disinfectant, after cleaning and rinsing. "
            "Below all lanes stands one bar: one product at a time, rinsed away before the next. Bleach meets water and nothing else.")
def lanes(c):
    page(c, FULL, 2.9)
    for k, (dirt, bottle, a, b) in enumerate(LANES):
        x = 1.33 + 2.7 * k
        top = box(c, x, 6.8, 2.4, 0.8, dirt, STONE, strong=True)
        low = box(c, x, 4.9, 2.4, 0.8, bottle, GOOD)
        link(c, top, low)
        c.text((x, 4.05), a, color="mutedtext")
        c.text((x, 3.62), b, color="mutedtext")
    box(c, 6.73, 2.35, 13.2, 1.0, "One product at a time, from its own bottle, rinsed away before the next one.", BAD, strong=True)
    box(c, 6.73, 0.85, 13.2, 1.0, "Bleach meets water and nothing else. If the label does not allow it, they do not meet.", BAD)

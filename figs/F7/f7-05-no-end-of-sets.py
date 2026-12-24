"""F7, Chapter 5, fig:mtx-no-end. A stair of sets for the six moves of ammonia."""

from _f7 import TURN, page
from _f7_05 import DARK, square, tint

from chb.figlib import FULL, figure

STEPS = (("1", "the number 1"), ("2", "arrows x, y"), ("3", "atoms H"), ("9", "arrows on H"), ("12", "arrows on all"), ("?", ""))


@figure("f7-05-no-end-of-sets", size=(FULL, 2.2), kind="story",
        alt="A stair with six steps that goes up to the right. On the steps stand the numbers 1, 2, 3, 9, 12 and a question mark. The words are: the number 1, arrows x and y, the hydrogen atoms, arrows on the hydrogen atoms, arrows on all atoms. The last step has a broken edge.")
def stair(c):
    page(c, FULL, 2.2)
    w = 2.1
    for k, (number, words) in enumerate(STEPS):
        x, h = 0.43 + w * k, 1.0 + 0.62 * k
        last = number == "?"
        square(c, (x, 0.35), (x + w, h), color="muted" if last else DARK, fill="white" if last else tint(TURN, 0.9 - 0.09 * k), width=1.0, dash="dashed" if last else "solid")
        c.text((x + w / 2, h + 0.42), number, size="large")
        if words:
            c.text((x + w / 2, 0.68), words, size="small", tick=True)

"""B1, Chapter 5, fig:fld-check-shows. Four sentences about the experiment, to be judged."""

from _b1 import STRUT, page
from _b1_ideas import box
from chb.figlib import FULL, figure

SAY = (("A", ("The letters of this chain are", "enough to fix its shape,", "in the right water.")), ("B", ("Every protein folds by itself", "in a glass.")),
       ("C", ("The S-S bridges lead the", "chain to its shape.")), ("D", ("In a cell nothing helps", "a chain.")))


@figure("b1-05-check-what-it-shows", size=(FULL, 1.75), kind="drawing",
        alt="Four boxes with sentences. A: The letters of this chain are enough to fix its shape, in the right water. B: Every protein folds by itself in a glass. C: The S-S bridges lead the chain to its shape. "
            "D: In a cell nothing helps a chain.")
def draw(c):
    page(c, FULL, 1.75)
    for k, (name, lines) in enumerate(SAY):
        x, y = 3.55 + 6.7 * (k % 2), 3.35 - 2.15 * (k // 2)
        box(c, x + 0.1, y, 5.4, 1.7, lines, line=0.47)
        c.text((x - 3.0, y), STRUT + rf"\textbf{{{name}}}")

"""S15, Chapter 11, fig:bur-start-and-end. Two readings and one volume."""

from _s15 import MARK, page
from _s15_11 import part, words

from chb.figlib import FULL, figure

START, END = 2.10, 23.45


@figure("s15-11-start-and-end", size=(FULL, 2.6), kind="drawing",
        alt="Two parts of the same burette. On the left, near the number 2, the liquid stands at 2.10 mL. On the right, near the numbers 23 and 24, it stands at 23.45 mL. An arrow goes from the first to the second, with the words 21.35 mL have left the tube.")
def f(c):
    page(c, FULL, 2.6)
    for x, v, a, name in ((2.3, START, 1.6, "at the start: 2.10 mL"), (11.0, END, 22.9, "at the end: 23.45 mL")):
        part(c, x, 1.2, 6.0, 1.3, a, a + 1.2, v, deep=0.26)
        words(c, x, 0.5, name)
    c.arrow((4.0, 3.5), (9.3, 3.5), color=MARK, width=1.8)
    words(c, 6.65, 4.0, f"{END - START:.2f} mL", color=MARK)
    words(c, 6.65, 3.05, ["have left the tube:", "the end minus the start"])

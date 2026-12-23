"""S15, Chapter 11, fig:bur-problem-burettes. Four burettes to read."""

from _s15 import page
from _s15_11 import part, words

from chb.figlib import FULL, figure

VALUES = (("A", 3.40, 2.8), ("B", 12.75, 11.9), ("C", 20.05, 19.5), ("D", 31.60, 30.9))


@figure("s15-11-problem-burettes", size=(FULL, 2.7), kind="drawing",
        alt="Parts of four burettes with a line for each tenth of a millilitre. In A the liquid is four small lines below 3. In B it is half way between the seventh and the eighth line below 12. In C it is half way between 20 and the first line below it. In D it is six lines below 31.")
def f(c):
    page(c, FULL, 2.7)
    for k, (name, v, a) in enumerate(VALUES):
        x = 1.75 + 3.4 * k
        part(c, x, 1.2, 6.3, 1.3, a, a + 1.2, v, deep=0.26)
        words(c, x, 0.5, name)

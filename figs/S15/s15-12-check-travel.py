"""S15, Chapter 12, fig:sig-check-travel. Three sums with half widths."""

from _s15 import STRUT, page
from _s15_12 import display

from chb.figlib import figure

assert f"{7.4 - 2.1:.1f}" == "5.3" and 12.0 / 4.0 == 3.0 and f"{75.2 / 10:.2f}" == "7.52"
SUMS = (("(a)", r"(7.4 $\pm$ 0.1) g $-$ (2.1 $\pm$ 0.1) g", r"5.3 g $\pm$ ?"), ("(b)", r"12.0 g (1 percent) $\div$ 4.0 mL (3 percent)", r"3.0 g/mL $\pm$ ?"),
        ("(c)", r"10 coins: 75.2 g $\pm$ 0.1 g", r"1 coin: 7.52 g $\pm$ ?"))


@figure("s15-12-check-travel", size=(5.0, 1.4), kind="drawing",
        alt=("Three sums. a: 7.4 plus or minus 0.1 g minus 2.1 plus or minus 0.1 g is 5.3 g with an empty half width. b: 12.0 g, 1 percent, "
             "divided by 4.0 mL, 3 percent, is 3.0 g/mL. c: 10 coins are 75.2 plus or minus 0.1 g, one coin is 7.52 g."))
def draw(c):
    page(c, 5.0, 1.4)
    for k, (name, words, end) in enumerate(SUMS):
        y = 2.95 - 1.1 * k
        c.text((0.3, y), STRUT + name, pos="right")
        c.text((1.1, y), STRUT + words, pos="right")
        display(c, 10.55, y, end, w=3.7, h=0.72)

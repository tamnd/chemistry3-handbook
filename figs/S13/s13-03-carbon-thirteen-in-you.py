"""S13, Chapter 3, fig:zed-carbon-thirteen. One hundred carbon atoms, one of them carbon-13."""

from _s13 import NONMETAL, page

from chb.figlib import WIDE, figure, tint

assert round(100 * 0.0106) == 1      # the share of carbon-13 is 1.06 percent


@figure("s13-03-carbon-thirteen-in-you", size=(WIDE, 1.45), kind="particles",
        alt=("One hundred circles in five rows of twenty, each with 12 in it. One circle is orange with a thick edge and has 13 in "
             "it."))
def hundred(c):
    page(c, WIDE, 1.45)
    for k in range(100):
        x, y = 0.66 + 0.5 * (k % 20), 3.0 - 0.55 * (k // 20)
        odd = k == 53
        c.circle((x, y), 0.22, color=NONMETAL if odd else "muted", width=1.8 if odd else 0.5, fill=tint(NONMETAL, 0.75) if odd else "white")
        c.label((x, y), "13" if odd else "12", pos="center", size="scriptsize")

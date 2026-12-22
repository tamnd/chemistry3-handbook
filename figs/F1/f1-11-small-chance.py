"""F1, Chapter 11, fig:cha-small-chance. A mean of four from 8 places, from 40 places, and from places without end."""

from _f1_11 import HEAVY, LIGHT, THIRD, binomial
from _f1_11b import bars, poisson

from chb.figlib import FULL, figure
from chb.figlib import physics as pl


@figure("f1-11-small-chance", size=(FULL, 2.2), aspect="auto", panels=3, share=False, kind="graph",
        alt="Three sets of bars, all with the mean 4. For 8 places with the chance one half the bars go from 0 to 8, and the highest one has "
            "27 percent. For 40 places with the chance 0.1 it has 21 percent. For places without end it has 20 percent, and the "
            "bars reach further to the right.")
def small_chance(*panels):
    sets = ((r"8 places, $p = 0.5$", binomial(8, 0.5), THIRD, 27.3), (r"40 places, $p = 0.1$", binomial(40, 0.1)[:12], LIGHT, 20.6),
            ("places without end", poisson(4, 11), HEAVY, 19.5))
    for c, (words, chances, color, top) in zip(panels, sets, strict=True):
        c.caption = words
        assert round(100 * max(chances), 1) == top
        pl.plot_frame(c, -0.8, 11.6, 0, 30, x="k", y=r"P(k)", yunit=r"\%", xticks=(0, 2, 4, 6, 8, 10), yticks=(0, 10, 20, 30), grid=False)
        bars(c, [100 * x for x in chances], color)

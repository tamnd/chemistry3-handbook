"""B3, Chapter 13, fig:sqc-price-and-years. Five texts, their years and their lengths, on a log scale."""

import math

from _b3_01 import plot, words
from _b3_12 import SHORT_ONE, page
from chb.figlib import FULL, figure

TEXTS = ((1977, "phage ΦX174", 5375, "5375"), (1982, "phage lambda", 48502, "48,502"), (1997, "E. coli", 4639221, "4,639,221"),
         (2001, "human, a draft", 3.0e9, "about 92 percent"), (2022, "human, no gap", 3054815472, "3,054,815,472"))


@figure("b3-13-price-and-years", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Five bars on a log scale from 1000 to ten thousand million letters. 1977 phage phi X 174 with 5375 letters, 1982 phage lambda with 48,502, 1997 Escherichia coli with 4,639,221, 2001 the human text as a draft, drawn pale and with a dashed border, and 2022 the human text without a gap with 3,054,815,472 letters.")
def price_and_years(c):
    page(c, FULL, 2.7)
    at = plot(c, 1.9, 1.35, 11.4, 4.6, (0, 5), (3, 10), [], [3, 5, 7, 9], "", "letters", ywords=["1000", "100,000", "10 million", "1000 million"])
    for k, (year, name, n, t) in enumerate(TEXTS):
        a, b = at(k + 0.2, 3), at(k + 0.8, math.log10(n))
        draft = year == 2001
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill="#DDE4F5" if draft else SHORT_ONE, color=SHORT_ONE, width=1.0, **({"dash": "dashed"} if draft else {}))
        m = (a[0] + b[0]) / 2
        words(c, m, b[1] + 0.27, "with gaps" if draft else t)
        words(c, m, 1.0, str(year))
        words(c, m, 0.5, name)

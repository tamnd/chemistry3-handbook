"""F1, Chapter 11, fig:cha-five-lines. The lines of carbon tetrabromide: a guess, and what follows from the shares."""

from _f1_11 import CBR4, HEAVY, LIGHT

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

MASSES = [12 + 4 * 79 + 2 * k for k in range(5)]
assert MASSES == [328, 330, 332, 334, 336]


@figure("f1-11-five-lines", size=(FULL, 2.2), aspect="auto", panels=2, share=False, kind="spectrum",
        alt="Two sets of five lines at the masses 328, 330, 332, 334 and 336. In the first all five have 20 percent. In the second "
            "they have 6.6, 25.6, 37.5, 24.4 and 5.9 percent.")
def five_lines(a, b):
    for c, shares, color, words in ((a, [0.2] * 5, HEAVY, "a guess: five equal lines"), (b, CBR4, LIGHT, "from the shares of the isotopes")):
        c.caption = words
        pl.plot_frame(c, 326.6, 337.4, 0, 45, x="", y="", xticks=MASSES, yticks=())
        for m, x in zip(MASSES, shares, strict=True):
            c.segment((m, 0), (m, 100 * x), color=color, width=2.6)
            c.text((m, 100 * x), f"{100 * x:.1f}", pos="above", gap=3, size="footnotesize")

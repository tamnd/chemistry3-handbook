"""O1, Chapter 13, fig:oxy-check-stops. Four alcohols for the check question."""

from _o1_13 import page, shape, words

from chb.figlib import FULL, figure

H = 1.15
FOUR = ("2-methylpropan-1-ol", "cyclohexanol", "2-methylbutan-2-ol", "propane-1-2-diol")


@figure("o1-13-check-where-it-stops", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four alcohols. 1: 2-methylpropan-1-ol. 2: cyclohexanol. 3: 2-methylbutan-2-ol. 4: propane-1,2-diol.")
def check_where_it_stops(c):
    page(c, FULL, H)
    for k, name in enumerate(FOUR):
        x = 1.85 + 3.35 * k
        shape(c, name, x, 1.4)
        words(c, x - 1.45, 2.6, f"{k + 1}", "accent")

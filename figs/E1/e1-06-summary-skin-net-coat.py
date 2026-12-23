"""E1, Chapter 6, fig:pan-summary-map. Three ways to stop rust and sticking, and what each of them needs."""

from _e1 import page
from _e1_06 import CHROME, HOT, OILY
from _e1_ideas import box, link

from chb.figlib import FULL, figure

LANES = (("skin", "stainless steel, aluminium", CHROME, "grows by itself", ("a scratch closes", "again in air or water"), ("food holds on:", "hot pan, some fat")),
         ("net", "iron with old oil", OILY, "a cook makes it", ("a scratch needs", "oil and an oven"), ("no long bath,", "no long sour sauce")),
         ("coat", "a pan with PTFE", "#0284C7", "a factory makes it", ("a deep scratch", "is the end of the pan"), ("never empty", "on the heat")))


@figure("e1-06-summary-skin-net-coat", size=(FULL, 3.15), kind="graph",
        alt="Three lanes from top to bottom. A skin on stainless steel and aluminium grows by itself, a scratch closes again, and food holds on, so it needs a hot pan and some fat. A net on iron with old oil is made by a "
            "cook, a scratch needs oil and an oven, and it takes no long bath and no long sour sauce. A coat of PTFE is made in a factory, a deep scratch is the end of the pan, and it is never empty on the heat.")
def lanes(c):
    page(c, FULL, 3.15)
    for k, (name, pan, colour, who, scratch, rule) in enumerate(LANES):
        x = 2.25 + 4.48 * k
        a = box(c, x, 7.3, 4.1, 1.05, [name, pan], colour, strong=True)
        b = box(c, x, 5.4, 4.1, 0.8, who, colour)
        d = box(c, x, 3.4, 4.1, 1.1, list(scratch), colour)
        e = box(c, x, 1.1, 4.1, 1.1, list(rule), HOT if k == 2 else colour, strong=k == 2)
        link(c, a, b)
        link(c, b, d)
        link(c, d, e)

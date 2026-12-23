"""P3, Chapter 4, fig:one-summary-one-way. The way of the chapter as a map."""

from _p3_04 import COLD, ENTROPY, GREY, HEAT, STOCK, WORK, page
from _p3_ideas import box, link

from chb.figlib import FULL, figure

H = 3.55


@figure("p3-04-summary-one-way", size=(FULL, H), kind="drawing",
        alt="A map. Events run one way, and the first law allows both ways. From there to Clausius and Kelvin, one law. With the slowest path they give the largest share, 1 minus T c over T h. From it follows that q over T "
            "comes back to zero on a round, and so there is the entropy S. At the end: the sum for system and room never falls.")
def way(c):
    page(c, FULL, H)
    a = box(c, 6.7, 8.4, 6.6, 0.75, "events run one way", STOCK, True)
    b = box(c, 3.0, 6.75, 5.0, 1.1, ["Clausius and Kelvin:", "one law, two sentences"], HEAT)
    d = box(c, 10.45, 6.75, 5.0, 1.1, ["the slowest path:", "it can turn round"], GREY)
    e = box(c, 6.7, 4.85, 5.6, 1.1, ["the best engine between two baths", r"$\eta_\mathrm{max} = 1 - T_\mathrm{c}/T_\mathrm{h}$"], WORK)
    f = box(c, 3.0, 2.85, 5.0, 1.1, ["on each round that can turn", r"$\oint \mathrm{d}q_\mathrm{rev}/T = 0$"], COLD)
    g = box(c, 10.45, 2.85, 5.0, 1.1, ["entropy, a function of state", r"$\Delta S = \int \mathrm{d}q_\mathrm{rev}/T$"], ENTROPY)
    h = box(c, 6.7, 0.75, 6.6, 1.1, ["for each real event", r"$\Delta S_\mathrm{sys} + \Delta S_\mathrm{surr} \ge 0$"], ENTROPY, True)
    for p, q in ((a, b), (a, d), (b, e), (d, e), (e, f), (f, g), (g, h)):
        link(c, p, q)

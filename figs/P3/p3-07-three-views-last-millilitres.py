"""P3, Chapter 7, fig:pot-three-views-last-millilitres. The lost 35 mL: what you see, a guess at the particles, the symbols."""

from _p3 import page
from _p3_07 import ALCOHOL, MASS_A, MASS_B, MIXED, M_A, M_B, WATER, cylinder, lines, tint, words

from chb.figlib import FULL, MARK, figure
from chb.figlib import particles as pt

COLOURS = "real"
N_WATER, N_ALCOHOL = 29, 9                                    # the ratio of the amounts, 27.71 to 8.57
na, nb = MASS_A / M_A, MASS_B / M_B
assert round(na / nb, 1) == round(N_WATER / N_ALCOHOL, 1) == 3.2
VA, VB = 17.47, 56.10                                         # cm3/mol, from the example of Section 7.4
assert round(na * VA) == 484 and round(nb * VB) == 481 and round(na * VA + nb * VB) == round(MIXED)


@figure("p3-07-three-views-last-millilitres", size=(FULL, 2.95), kind="three-views",
        alt="Three panels. What you see: a cylinder whose liquid ends a little under the mark of one litre. What the particles "
            "do, a guess: before the mixing, large and small balls in two layers; afterwards the same balls mixed, with a lower "
            "surface. The symbols: 27.71 mol of water times 17.47 plus 8.57 mol of alcohol times 56.10 give 965 mL.")
def views(c):
    page(c, FULL, 2.95)
    for x, t in ((1.7, "You see"), (6.35, "The particles, a guess"), (11.35, "The symbols")):
        words(c, (x, 7.15), t, color="mutedtext")
    for x in (3.25, 9.3):
        c.segment((x, 0.3), (x, 6.8), color="light", width=0.8)
    cylinder(c, 1.2, 0.8, 1.0, 5.0, [(MIXED, "#5F6B78")])
    c.segment((0.6, 5.8), (1.95, 5.8), width=0.8, dash="dashed")
    words(c, (1.95, 5.95), "1000", pos="right", gap=1)
    words(c, (1.95, 5.48), "965 mL", pos="right", gap=1)
    # the particles
    r, big = 0.19, 0.30
    x0, x1, y = 3.6, 6.0, 0.8
    below, h1 = pt.pour([big] * N_ALCOHOL, x0, x1, y, seed=4, filled=0.76)
    above, h2 = pt.pour([r] * N_WATER, x0, x1, h1, seed=2, filled=0.76)
    for p in below:
        c.circle(p, big, fill=tint(ALCOHOL, 0.45), color=ALCOHOL, width=0.6, layer=MARK)
    for p in above:
        c.circle(p, r, fill=tint(WATER, 0.55), color=WATER, width=0.6, layer=MARK)
    c.path([(x0, 6.0), (x0, y), (x1, y), (x1, 6.0)], width=1.0)
    s = 2.95
    mixed, h3 = pt.pour([big] * N_ALCOHOL + [r] * N_WATER, x0 + s, x1 + s, y, seed=7, filled=0.84)
    for k, p in enumerate(mixed):
        colour, q, t = (ALCOHOL, big, 0.45) if k < N_ALCOHOL else (WATER, r, 0.55)
        c.circle(p, q, fill=tint(colour, t), color=colour, width=0.6, layer=MARK)
    c.path([(x0 + s, 6.0), (x0 + s, y), (x1 + s, y), (x1 + s, 6.0)], width=1.0)
    assert h3 < h2 - 0.1
    c.segment((x0, h2), (x1 + s, h2), width=0.7, dash="dashed", color="muted")
    words(c, ((x0 + x1) / 2, 0.42), "before")
    words(c, ((x0 + x1) / 2 + s, 0.42), "after")
    lines(c, (11.35, 6.1), ["one mole of water:", "$V_\\mathrm{A} = 17.47$ cm³", "", "one mole of alcohol:",
                            "$V_\\mathrm{B} = 56.10$ cm³"], step=0.46)
    lines(c, (11.35, 3.3), ["$n_\\mathrm{A}V_\\mathrm{A} + n_\\mathrm{B}V_\\mathrm{B}$", "$= 484 + 481$ mL",
                            "$= 965$ mL"], step=0.6)

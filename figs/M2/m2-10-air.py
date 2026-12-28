"""M2 Chapter 10, Section 10.3: oxygen builds one more pair of places, the equation with three balances, and the slopes on log paper."""

from _m2_10 import *
from chb.figlib import WIDE


@figure("m2-10-oxygen-builds-a-layer", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Three panels of a layer of iron and oxide ions. First an oxygen atom without a charge lands on the top row. Then it is an oxide ion, and two iron ions have three charges. At last an iron ion from the inside sits beside it on the top row, and its place inside is empty.")
def builds(c):
    page(c, FULL, 2.3)
    s = 0.74
    for k, text in enumerate(("an oxygen atom lands", "two irons give electrons", "one iron walks out")):
        x = 0.72 + 4.55 * k
        three = ((0, 2), (3, 1)) if k else ()
        at = layer(c, x, 1.35, 5, 4, s, "Fe2+", "O2-", faults={(2, 2): None} if k == 2 else {}, skip=three)
        for p in three:
            ion(c, *at(*p), "Fe3+", s)
        if k == 0:
            p = at(1, 4.1)
            c.circle(p, 0.4 * s, fill="#E5E7EB", color=GREY, width=1.1)
            words(c, *p, "O")
        else:
            ion(c, *at(1, 4), "O2-", s)
        if k == 2:
            ion(c, *at(2, 4), "Fe2+", s)
            arrow(c, at(2.32, 2.35), at(2.4, 3.8), "ink", -0.35)
        words(c, x + 2 * s, 0.45, text)


@figure("m2-10-equation-with-three-balances", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="The equation: two irons on their places and half an oxygen molecule become two irons with one more charge, one empty place for iron and one oxide ion on its place. The table counts places, atoms and charge before and after. Places: 2 for iron, then 3 for iron and 1 for oxygen, one more of each kind. Atoms: 2 Fe and 1 O on both sides. Charge: 0 and 2 minus 2, equal to 0.")
def balances(c):
    page(c, FULL, 2.35)
    c.text((1.27 * FULL, 5.15), r"$2\,\mathrm{Fe_{Fe}^{\times}} + \frac{1}{2}\,\mathrm{O_2} \;\rightarrow\; 2\,\mathrm{Fe_{Fe}^{\bullet}} + \mathrm{V_{Fe}^{\prime\prime}} + \mathrm{O_O^{\times}}$", gap=0)
    w = (2.3, 2.7, 4.3, 3.5)
    table(c, 0.45, 4.35, w, [["count", "before", "after", "result"], ["places", "2 for iron", "3 for iron, 1 for oxygen", "one more of each"], ["atoms", "2 Fe, 1 O", "2 Fe, 1 O", "equal"], ["charge", "0", r"$2\cdot(+1) - 2 + 0$", "equal"]], line=0.82,
          inks={(1, 3): RIGHT, (2, 3): RIGHT, (3, 3): RIGHT})


def logpaper(c, w, xs, ys, x=1.7, h=4.3, y=1.25, step=2, ylabel="share of empty places"):
    return plot(c, x, y, w, h, xs, ys, range(xs[0], xs[1] + 1, step), range(math.ceil(ys[0]), math.floor(ys[1]) + 1), "pressure of oxygen in bar", ylabel, xwords=[tens(k) for k in range(xs[0], xs[1] + 1, step)], ywords=[tens(k) for k in range(math.ceil(ys[0]), math.floor(ys[1]) + 1)])


@figure("m2-10-sixth-root", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Share of empty places for iron against the pressure of oxygen, both on a scale of powers of ten. The line for the empty places goes from two in ten thousand at ten to the minus ten bar to nearly five in a thousand at ten to the minus two bar. A second line, two times higher, stands for iron with three charges. Two marked points: 64 times the pressure gives 2 times the empty places.")
def sixth(c):
    page(c, FULL, 2.7)
    at = logpaper(c, 7.3, (-10, -2), (-4, -1.7), h=4.5)
    v = lambda a: -3 + (a + 6) / 6
    curve(c, at, v, -10, -2, POS, 2.3)
    curve(c, at, lambda a: v(a) + math.log10(2), -10, -2, OTHER, 2.0, dash="dashed")
    a, b = -7, -7 + math.log10(64)
    c.path([at(a, v(a)), at(b, v(a)), at(b, v(b))], color="ink", width=1.0)
    dot(c, at(a, v(a)), POS)
    dot(c, at(b, v(b)), POS)
    p, q = at((a + b) / 2, v(a)), at(b, (v(a) + v(b)) / 2)
    words(c, p[0], p[1] - 0.3, r"$\times\,64$")
    words(c, q[0] + 0.15, q[1], r"$\times\,2$", "right")
    words(c, 9.25, at(0, v(-2) + math.log10(2))[1], "iron with 3+", "right", OTHER)
    words(c, 9.25, at(0, v(-2))[1] - 0.15, "empty places", "right", POS)
    note(c, 13.35, 0.47, "model")


@figure("m2-10-slopes-tell-the-charge", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Three lines of different slope through one point on log paper. The empty place that keeps two charges rises by one step in six steps of pressure, that with one charge by one step in four, that without a charge by one step in two.")
def slopes(c):
    page(c, FULL, 2.7)
    at = logpaper(c, 6.6, (-10, -2), (-5.3, -0.7), h=4.5)
    for d, ink, sign, text in ((2, POS, r"$\mathrm{V_{Fe}^{\times}}$", "no charge, slope 1/2"), (4, AMBER, r"$\mathrm{V_{Fe}^{\prime}}$", "one charge, slope 1/4"), (6, TEAL, r"$\mathrm{V_{Fe}^{\prime\prime}}$", "two charges, slope 1/6")):
        curve(c, at, lambda a, d=d: -3 + (a + 6) / d, -10, -2, ink, 2.2)
        y = at(0, -3 + 4 / d)[1] - (0.18 if d == 6 else 0)
        words(c, 8.5, y, sign, "right", ink)
        words(c, 9.4, y, text, "right", ink)
    note(c, 13.35, 0.47, "model")


@figure("m2-10-check-slope", size=(WIDE, 2.45), aspect="auto", kind="graph",
        alt="Five open rings on log paper. From ten to the minus eight to ten to the minus four bar the share of empty places grows from one in ten thousand to one in a thousand.")
def check(c):
    page(c, WIDE, 2.45)
    at = logpaper(c, 7.2, (-9, -3), (-4.4, -2.6), h=3.85, step=1)
    for a, d in ((-8, 0.0), (-7, 0.02), (-6, -0.015), (-5, 0.015), (-4, 0.0)):
        dot(c, at(a, -4 + (a + 8) / 4 + d), "ink", 0.12, True)
    note(c, 10.4, 0.47, "invented")

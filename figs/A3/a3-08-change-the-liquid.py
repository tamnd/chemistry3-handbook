"""A3, Chapter 8, fig:ppr-change. The shares of two substances against the share of water, crossing at one half."""

from _a3_08 import FIRST, GREY, SECOND, math, model, np, oval, page, plot, spot, strip, words

from chb.figlib import FULL, figure

H = 3.3
share = lambda x, k: 1 / (1 + math.exp(-k * (x - 0.5)))


@figure("a3-08-change-the-liquid", size=(FULL, H), kind="graph",
        alt="The share of time in the liquid, 0 to 1, against the share of water in the liquid. The line of substance 1 rises steeply from 0.05 to 0.95. The dashed"
            " line of substance 2 rises gently from 0.27 to 0.73. They cross at 0.5. Marks A, B and C stand at the left, in the middle and at the right.")
def change(c):
    page(c, FULL, H)
    f = plot(c, (1.4, 1.75, 9.6, 7.3), (0, 1), (0, 1), (0, 0.5, 1), (0, 0.25, 0.5, 0.75, 1), "", r"$R_\mathrm{f}$", xlabels=("", "", ""))
    words(c, 1.4, 1.3, "little water", pos="right")
    words(c, 9.6, 1.3, "much water", pos="left")
    words(c, 5.5, 0.8, "in the liquid")
    for k, ink, dash in ((6, FIRST, "solid"), (2, SECOND, "densely dashed")):
        c.path([spot(f, x, share(x, k)) for x in np.linspace(0, 1, 80)], color=ink, width=2.0, dash=dash)
    words(c, *spot(f, 0.98, 0.90), "1", FIRST, "left")
    p = spot(f, 0.72, 0.9)
    words(c, p[0], p[1], "substance 1", FIRST, "left")
    p = spot(f, 0.98, 0.62)
    words(c, p[0], p[1], "substance 2", SECOND, "left")
    for j, (x, t) in enumerate(((0.15, "A"), (0.5, "B"), (0.85, "C"))):
        c.segment(spot(f, x, 0), spot(f, x, 1), color=GREY, width=0.9, dash="dashed")
        words(c, spot(f, x, 0)[0] + 0.2, spot(f, x, 0.05)[1], t, "mutedtext")
        u = 10.55 + 1.1 * j
        at = strip(c, u, 2.0, 0.85, 0.082, front=60, low=-7, high=66)
        if x == 0.5:
            oval(c, u, at(30), 0.27, 0.23, FIRST, 0.25)
            oval(c, u, at(30), 0.12, 0.1, SECOND, 0.75)
        else:
            oval(c, u, at(60 * share(x, 6)), 0.26, 0.2, FIRST, 0.25)
            oval(c, u, at(60 * share(x, 2)), 0.26, 0.2, SECOND, 0.25, ring=True)
        words(c, u, 1.05, t)
    model(c, 13.3, 8.0)

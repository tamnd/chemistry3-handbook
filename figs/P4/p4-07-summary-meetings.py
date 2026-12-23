"""P4, Chapter 7, fig:hit-summary. Four steps from a size to a rate constant."""

from _p4_07 import FULL, INK, MODEL, ONE, OTHER, READY, SHAPE, area, ball, bar, card, frame, label, math, np, page, share, tint

from chb.figlib import figure
from chb.figlib import particles as pt

H = 2.5


@figure("p4-07-summary-meetings", size=(FULL, H), kind="drawing",
        alt="Four cards in a row, joined by arrows. The tube: sigma times the mean relative speed. The pairs: a table of pairs, and the Avogadro constant. "
            "The good share: the tail of an exponential. The factor P: for everything that balls do not know.")
def summary_meetings(c):
    page(c, FULL, H)
    y = 3.45
    for i, (head, foot, more, col) in enumerate((("the tube", r"$\sigma\,\bar v_\mathrm{r}$", "one molecule", ONE), ("the pairs", r"$\times\,N_\mathrm{A}[\mathrm{A}][\mathrm{B}]$", "all meetings", MODEL),
                                                 ("the good share", r"$\times\,\mathrm{e}^{-E_0/RT}$", "enough along the line", READY), ("the factor", r"$\times\,P$", "all that balls lack", SHAPE))):
        x0 = 0.25 + 3.33 * i
        card(c, x0, 0.4, x0 + 2.95, 5.95, color=col, fill=tint(col, 0.95))
        label(c, x0 + 1.47, 5.5, head, col, "center", size="")
        label(c, x0 + 1.47, 1.6, foot, INK, "center", size="")
        label(c, x0 + 1.47, 0.85, more, "muted", "center")
        if i:
            c.arrow((x0 - 0.36, y), (x0 - 0.03, y), color=INK, width=1.2)
    c.polygon([(0.6, y - 0.6), (2.95, y - 0.6), (2.95, y + 0.6), (0.6, y + 0.6)], color=ONE, width=0.8, fill=tint(ONE, 0.85))
    ball(c, 0.85, y, 0.3, ONE, 0.4)
    c.arrow((1.15, y), (2.8, y), color=ONE, width=0.9, dash="dashed")
    ball(c, 2.15, y + 0.42, 0.3, OTHER)
    for i in range(4):
        for j in range(3):
            u, v = 4.16 + 0.48 * i, y - 0.72 + 0.48 * j
            c.polygon([(u, v), (u + 0.48, v), (u + 0.48, v + 0.48), (u, v + 0.48)], color=MODEL, width=0.6, fill=tint(MODEL, 0.85))
    f = frame(c, (0, 4), (0, 1), (7.45, y - 0.9, 9.45, y + 0.9))
    area(c, f, [(1.6, 0), *[(q, math.exp(-q)) for q in np.linspace(1.6, 4, 30)], (4, 0)], READY, 0.4)
    c.arrow(f(0, 0), (9.65, y - 0.9), width=0.7)
    c.arrow(f(0, 0), (7.45, y + 1.15), width=0.7)
    f.curve(lambda q: math.exp(-q), 0, 4, color=INK, width=1.5)
    pt.molecule(c, (10.85, y), "NO", r=0.3, turn=180)
    pt.molecule(c, (12.3, y - 0.1), "O3", r=0.3)

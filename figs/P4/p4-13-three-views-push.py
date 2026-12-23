"""P4, Chapter 13, fig:jum-three-views. A push on a mixture at rest, in three views."""

from _p4_13 import FORWARD, FULL, HIDDEN, PUSH, card, cell, frame, lines, math, page, pt, way

from chb.figlib import figure


@figure("p4-13-three-views-push", size=(FULL, 2.6), kind="drawing",
        alt="Three cards. What you see: a small cell and a line that goes up after a push and becomes level. Particles: an oxonium ion with three "
            "hydrogens and a hydroxide ion move to each other and become two water molecules. Symbols: x equals x zero times e to the minus t over tau.")
def views(c):
    page(c, FULL, 2.6)
    for i, words in enumerate(("what you see", "particles", "symbols")):
        x0 = 0.05 + 4.5 * i
        card(c, x0, 0.1, x0 + 4.35, 5.95)
        c.text((x0 + 2.17, 6.27), words, pos="center", color="muted")
    cell(c, 2.2, 3.75, 1.0, 1.7, HIDDEN, 0.7)
    f = frame(c, (-1, 5), (0, 1.2), (0.7, 0.95, 3.6, 2.7))
    f.axes("t", "", "", "", xticks=(), yticks=(), over=0.25)
    f.curve(lambda t: 0.15 if t < 0 else 0.15 + 0.85 * (1 - math.exp(-t)), -1, 5, color=HIDDEN, width=2.0, n=300)
    way(c, tuple(f(0, 0.95)), tuple(f(0, 0.3)), color=PUSH, width=1.6)
    c.text(tuple(f(0.1, 1.08)), "push", pos="center", color=PUSH)
    pt.molecule(c, (5.6, 4.6), "H3O+", 0.36, 0)
    pt.molecule(c, (7.95, 4.6), "OH-", 0.36, 0)
    way(c, (6.25, 4.6), (6.75, 4.6), color=FORWARD, width=1.6)
    way(c, (7.4, 4.6), (6.95, 4.6), color=FORWARD, width=1.6)
    c.label((5.6, 5.45), "\\mathrm{H_3O^+}", pos="center")
    c.label((7.95, 5.45), "\\mathrm{OH^-}", pos="center")
    way(c, (6.75, 3.75), (6.75, 2.95), width=1.2)
    pt.molecule(c, (6.05, 2.2), "H2O", 0.36, 0)
    pt.molecule(c, (7.45, 2.2), "H2O", 0.36, 30)
    c.text((6.75, 1.0), "two molecules of water", pos="center")
    c.label((11.2, 4.6), "x = x_0\\,e^{-t/\\tau}", pos="center", size="normalsize")
    lines(c, 11.2, 3.3, "$x$: how far it still is", "from the new rest", "$\\tau$: the time after which", "37 percent are left")

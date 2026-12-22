"""P1, Chapter 8, fig:pul-sharing-is-wrong. Three guesses for the price of one electron of helium, and the measured one."""

from _p1_08 import FIRST, LEFT, PULL, PUSH, RYDBERG, cloud, electron, nucleus

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

GUESSES = {"shared": RYDBERG, "no push": 4 * RYDBERG}
assert [round(v, 1) for v in GUESSES.values()] == [13.6, 54.4] and round(FIRST["He"], 1) == 24.6


@figure("p1-08-sharing-is-wrong", size=(FULL, 2.9), kind="drawing",
        alt="Three helium atoms with a nucleus of 2 plus and two electrons. Left, the pull is shared and each electron "
            "gets an arrow of length 1: the price would be 13.6 eV. Right, each electron feels the whole pull of 2 and "
            "no push: the price would be 54.4 eV. In the middle each electron feels the whole pull of 2 and a small push "
            "of the other electron. Below, an axis of the price in eV shows that the measured value, 24.6 eV, lies "
            "between the two others.")
def sharing_is_wrong(c):
    for x, pull, push, word in ((0, 1, 0, "the pull is shared"), (5.2, 2, 0.66, "whole pull, some push"),
                                (10.4, 2, 0, "whole pull, no push")):
        cloud(c, x, 2.9, 1.75)
        nucleus(c, x, 2.9, 2, r=0.36)
        for s in (-1, 1):
            y = 2.9 + s * 0.0
            ex = x + s * 1.55
            c.arrow((ex, y), (ex - s * 0.55 * pull, y), color=PULL, width=2.0)
            if push:
                c.arrow((ex, y), (ex + s * 0.55 * push * 1.6, y), color=PUSH, width=2.0)
            electron(c, ex, y, r=0.16)
        c.text((x, 5.0), word)
    f = ph.Frame(c, (0, 60), (0, 1), box=(-1.2, -0.9, 11.4, 0.1))
    c.path([f(0, 0), f(60, 0)], color="ink", width=0.7, arrow="->")
    for t in range(0, 61, 10):
        c.tick(f(t, 0), (0, 1))
        c.label(f(t, 0), str(t), pos="below", size="footnotesize", gap=3, tick=True)
    c.label(f(60, 0), r"E_\mathrm{i}\;(\mathrm{eV})", pos="right", gap=3)
    for v, x, colour in ((GUESSES["shared"], 0, "ink"), (FIRST["He"], 5.2, LEFT), (GUESSES["no push"], 10.4, "ink")):
        c.path([(x, 1.05), f(v, 0) + (0, 0.42)], color=colour, width=0.6, dash="dashed" if colour == "ink" else "solid")
        c.point(f(v, 0), color=colour, r=2.6)
    c.text(f(FIRST["He"], 0) + (0.12, 0.3), "measured", pos="right", color=LEFT)

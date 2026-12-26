"""T1, Chapter 4, Section 4. fig:rxb-air-exactly-enough. One molecule of methane with the needed air, and with half as much again."""

from _t1 import page, words
from _t1_04 import MASS, block, card, react

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

H = 3.3


@figure("t1-04-air-exactly-enough", size=(FULL, H), kind="particles",
        alt="Two panels. Left, the needed air: one methane and two oxygen go in with a bar of 7.5 nitrogen, and one carbon dioxide and two water come out with the same bar. Right, half as much air again: one methane and three oxygen go in with a longer bar of 11.3 nitrogen, and one carbon dioxide, two water and one oxygen come out with the same longer bar.")
def way(c):
    page(c, FULL, H)
    r = 0.27
    for x0, excess, title in ((0.15, 0.0, "the needed air"), (6.85, 0.5, "half as much air again")):
        o2 = 2 * (1 + excess)
        n2 = o2 * 79 / 21
        feed = {"CH4": 1, "O2": o2, "N2": n2}
        out = react(feed, (1, {"CH4": -1, "O2": -2, "CO2": 1, "H2O": 2}))
        assert abs(out["N2"] - n2) < 1e-9
        card(c, x0, 0.15, x0 + 6.45, 8.2, title)
        for y, flows, word in ((6.4, feed, "in"), (2.6, out, "out")):
            words(c, x0 + 0.55, y, word, colour="mutedtext")
            x = x0 + 1.6
            for s in ("CH4", "CO2", "H2O", "O2"):
                for _ in range(round(flows.get(s, 0))):
                    pt.molecule(c, (x, y), s, r=r, turn=90 if s in ("O2", "CO2") else 0)
                    x += 1.15 if s in ("CH4", "H2O") else 0.95
            block(c, x0 + 1.1, y - 1.75, x0 + 1.1 + 0.44 * n2, y - 1.15, MASS, 0.7)
            words(c, x0 + 1.1 + 0.22 * n2, y - 1.45, f"{n2:.1f} nitrogen")
        c.arrow((x0 + 3.2, 4.45), (x0 + 3.2, 3.55), color="muted", width=1.4)

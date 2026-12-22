"""P2, Chapter 9, fig:buf-citrate-protons. How many protons a citrate holds on average, from the mixture M to the cup R."""

from _p2_09 import BASE, CITRIC

from chb.figlib import FULL, figure
from chb.figlib import physics as pl


def held(ph):
    """The mean number of the three acid protons that are still on a citrate at this pH."""
    h, t = 10 ** -ph, [1.0]
    for k in CITRIC:
        t.append(t[-1] * k / h)
    return sum((3 - i) * a for i, a in enumerate(t)) / sum(t)


M, R = 6.3, 4.9
assert round(held(R) - held(M), 2) == 0.90, (held(M), held(R))


@figure("p2-09-citrate-protons", size=(FULL, 2.5), kind="graph",
        alt="The mean number of protons on a citrate against the pH from 2 to 8. The curve falls from nearly 3 to nearly 0 in one long slope. From pH "
            "6.3, the mixture M, back to 4.9, the end of the duel, it climbs by 0.90.")
def citrate_protons(c):
    f = pl.Frame(c, (2, 8), (0, 3.2), box=(0, 0, 11.6, 7.0))
    f.axes(r"\mathrm{pH}", r"\text{protons on a citrate}", "", "", xticks=range(2, 9), yticks=(0, 1, 2, 3), over=0.25)
    c.curve([f(2 + 6 * i / 300, held(2 + 6 * i / 300)) for i in range(301)], color="accent", width=1.8)
    for p in (M, R):
        c.segment(f(p, 0), f(p, held(p)), width=0.9, dash="dashed")
        c.segment(f(p, held(p)), f(7.55, held(p)), width=0.7, color="muted")
        c.points([f(p, held(p))], r=3.2)
    c.segment(f(7.45, held(M)), f(7.45, held(R)), color=BASE, width=1.6, arrow="->")
    c.text(f(7.6, (held(M) + held(R)) / 2), "0.90 taken in", pos="right", gap=4, color=BASE)
    c.text(f(M, 0.1), "M", pos="left", gap=5)
    c.text(f(R, 0.1), "R", pos="left", gap=5)
    c.view(-1.2, 17.0, -1.2, 7.9)

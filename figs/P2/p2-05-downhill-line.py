"""P2, Chapter 5, fig:far-downhill-line. The Gibbs energy of the splitting of N2O4 against the quotient, at 25 °C."""

import math

from _p2_05 import BACKWARD, K_SPLIT, RT

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

START = 4.73                                           # kJ/mol, the standard value


def gibbs(e):
    return START + RT * math.log(10) * e


Q = (0.10 ** 2 / 0.90, 0.90 ** 2 / 0.10)               # the two mixtures of ex:far-which-way
assert [f"{gibbs(math.log10(q)):.1f}" for q in Q] == ["-6.4", "9.9"] and abs(gibbs(math.log10(K_SPLIT))) < 0.01


@figure("p2-05-downhill-line", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="The change of the Gibbs energy for splitting against the quotient from 0.001 to 100 on a log scale. The line rises "
            "from minus 12.4 to plus 16.1 kilojoules per mole. It crosses zero at K, 0.148. At a quotient of 1 it is at plus 4.73. "
            "Left of K the reaction splits pairs, right of K it joins molecules. Two dots mark the mixtures with 0.011 and 8.1.")
def downhill_line(c):
    pl.plot_frame(c, -3, 2, -15, 20, x="Q_\\mathrm{r}", y="", xticks=(), yticks=(-15, -10, -5, 0, 5, 10, 15, 20))
    c.label((-3, 20), r"\Delta G,\ \mathrm{kJ/mol}", pos="above right", gap=8)
    for e, w in ((-3, "0.001"), (-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10"), (2, "100")):
        c.tick((e, -15), (0, 1), 4)
        c.text((e, -15), w, pos="below", gap=5)
    k = math.log10(K_SPLIT)
    c.segment((-3, 0), (2, 0), color="ink", width=0.9)
    c.segment((k, -15), (k, 0), color="muted", width=0.9, dash="dashed")
    c.segment((-3, gibbs(-3)), (k, 0), color="accent", width=1.6)
    c.segment((k, 0), (2, gibbs(2)), color=BACKWARD, width=1.6)
    for q, col in zip(Q, ("accent", BACKWARD), strict=True):
        c.point((math.log10(q), gibbs(math.log10(q))), r=2.6, color=col)
    c.point((k, 0), r=2.8)
    c.label((k, -13), "K = 0.148", pos="right", gap=4)
    c.point((0, START), r=2.6)
    c.label((0, START), r"\Delta G^\circ = 4.73", pos="below right", gap=4)
    c.text((-2.85, 5), "pairs split", pos="right", gap=0, color="accent")
    c.text((0.05, 16), "molecules join", pos="center", gap=0, color=BACKWARD)

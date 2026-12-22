"""P2, Chapter 5, fig:far-same-k-many-mixtures. Seven mixtures of acid and alcohol, and the curve of one number, K = 4."""

from _p2_05 import MIXES, ester_end

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl


@figure("p2-05-same-k-many-mixtures", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="Moles of ester at the end against the moles of alcohol for one mole of acid, from 0 to 8. The seven measured points "
            "from 0.05 to 0.966 mole lie on one curve that rises fast and then bends toward one. The curve has K equal to 4.")
def same_k_many_mixtures(c):
    pl.plot_frame(c, 0, 8, 0, 1, x="\\text{alcohol}", y="", xunit="mol", xticks=range(9), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1))
    c.curve([(8 * (i / 200) ** 2, ester_end(8 * (i / 200) ** 2)) for i in range(201)], color="accent")
    for m, x in MIXES:
        assert abs(x - ester_end(m)) < 0.015
        c.point((m, x), r=2.3)
    c.label((4.6, 0.80), "K = 4", pos="right", color="accent")
    c.text((0, 1), "ester, mol", pos="above", gap=14)

"""P2, Chapter 9, fig:buf-capacity-curve. The buffer capacity against the pH: a hill at the pKa between two walls."""

from _p2_09 import beta

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

assert round(beta(0.20, 4.76), 3) == 0.115 and round(beta(0.10, 4.76), 3) == 0.058
assert round(beta(0, 2), 3) == 0.023 and round(beta(0, 7), 7) == 5e-7
assert 0.33 < (beta(0.2, 5.76) - beta(0, 5.76)) / (beta(0.2, 4.76) - beta(0, 4.76)) < 0.332


@figure("p2-09-capacity-curve", size=(FULL, 3.0), kind="graph", aspect="auto",
        alt="The buffer capacity in moles per litre against the pH from 1 to 13. Two hills stand at pH 4.76. The one for "
            "0.20 mol/L of both partners together is 0.115 high, the one for 0.10 mol/L is half as high. One step away "
            "from the top a third is left. A dashed line for water is zero in the middle and climbs like a wall below pH 2 "
            "and above pH 12.")
def capacity_curve(c):
    pl.plot_frame(c, 1, 13, 0, 0.15, x="\\mathrm{pH}", y="\\beta", yunit="mol/L", xticks=range(1, 14),
                  yticks=(0, 0.05, 0.10, 0.15), yticklabels=("0", "0.05", "0.10", "0.15"))
    grid = [1.2 + k / 40 for k in range(465)]
    for total, words, at, pos in ((0.20, "0.20\\ \\mathrm{mol/L}", 4.95, "right"), (0.10, "0.10\\ \\mathrm{mol/L}", None, None)):
        c.curve([(x, beta(total, x)) for x in grid if beta(total, x) <= 0.15], color="accent", width=1.7)
        if at:
            c.label((at, beta(total, at)), words, pos=pos, tick=True, gap=8)
    c.label((4.76, 0.012), "0.10\\ \\mathrm{mol/L}", pos="center", tick=True)
    c.curve([(x, beta(0, x)) for x in grid if beta(0, x) <= 0.15], color="ink", width=1.1, dash="dashed")
    c.segment((4.76, 0.115), (4.76, 0.13), color="muted", width=0.7)
    c.label((4.76, 0.13), "\\mathrm{pH}=\\mathrm{p}K_\\mathrm{a}", pos="above", tick=True, gap=1)
    for x in (3.76, 5.76):
        c.point((x, beta(0.20, x)), color="ink", r=2.4)
    c.label((5.76, beta(0.20, 5.76)), "\\mathrm{one\\ step\\ away}", pos="right", tick=True, gap=6)
    c.label((11.75, 0.03), "\\mathrm{water}", pos="left", tick=True, gap=2)

"""P1, Chapter 9, fig:bon-flame-ledger. The account of methane in a flame: up to the loose atoms, and down again."""

from _p1_09 import COST, DOWN, MARK, PAY, UP

from chb.figlib import FULL, figure
from chb.figlib import elements as el

K = 1.45e-3                                                  # units of the drawing for one kJ/mol
IN, OUT = el.role("heat in"), el.role("heat out")


@figure("p1-09-flame-ledger", size=(FULL, 3.5), kind="energy-profile",
        alt="A ladder of energy, to scale. From methane and two oxygen molecules two arrows go up to the loose atoms: "
            "1663.5 kJ for four C-H bonds and 996.7 kJ for two oxygen molecules. From the atoms two arrows go down: "
            "1608.6 kJ for carbon dioxide and 1854.0 kJ for two water molecules. They end 802.4 kJ below the start.")
def flame_ledger(c):
    def level(x0, x1, e, words, pos="above"):
        c.segment((x0, K * e), (x1, K * e), width=1.6)
        c.text(((x0 + x1) / 2, K * e), words, pos=pos, gap=3)

    level(0, 2.6, 0, "", "below")
    c.label((1.3, 0), r"\mathrm{CH_4 + 2\,O_2}", pos="below", gap=4)
    level(2.6, 6.4, UP, "")
    c.label((4.5, K * UP), r"\mathrm{C + 4\,H + 4\,O}\ \text{, loose atoms}", pos="above", gap=4)
    level(6.4, 9.0, UP - DOWN, "")
    c.label((7.7, K * (UP - DOWN)), r"\mathrm{CO_2 + 2\,H_2O}", pos="below", gap=4)
    at = 0.0
    for (words, e), name in zip(COST.items(), (r"4\ \mathrm{C{-}H}", r"2\ \mathrm{O_2}"), strict=True):
        c.arrow((2.95, K * at), (2.95, K * (at + e)), color=IN, width=2.2)
        c.label((2.95, K * (at + e / 2)), name + rf"\text{{ cost }}{e + 1e-9:.1f}", pos="left", color=IN, gap=5)
        at += e
    for (words, e), name in zip(PAY.items(), (r"\mathrm{CO_2}", r"2\ \mathrm{H_2O}"), strict=True):
        c.arrow((6.05, K * at), (6.05, K * (at - e)), color=OUT, width=2.2)
        c.label((6.05, K * (at - e / 2)), name + rf"\text{{ pay }}{e + 1e-9:.1f}", pos="right", color=OUT, gap=5)
        at -= e
    c.path([(2.6, 0), (9.6, 0)], color="muted", width=0.7, dash="dashed")
    c.arrow((8.7, 0), (8.7, K * (UP - DOWN)), color=MARK, width=2.6)
    c.text((8.7, K * (UP - DOWN) / 2), "802.4: the heat", pos="right", color=MARK, gap=5)
    c.text((-0.2, K * UP), "kJ for one mole", pos="right", gap=0)

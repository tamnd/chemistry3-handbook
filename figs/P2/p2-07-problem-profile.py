"""P2, Chapter 7, fig:cat-problem-profile. Dinitrogen monoxide falls apart in the gas; the reader draws the path on gold."""

from _p2_07 import N2O_END, N2O_GAS, PEROXIDE

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch


@figure("p2-07-problem-profile", size=(WIDE, 2.5), kind="energy-profile",
        alt="An energy profile for one mole of dinitrogen monoxide. The hill in the gas is 245 kilojoule per mole high. The end, "
            "nitrogen and half a mole of oxygen, lies 82 kilojoule per mole below the start.")
def problem_profile(c):
    p = ch.profile(c, (0, N2O_GAS, N2O_END), source="hinshelwood1929, wagman1968", color=PEROXIDE, height=5.4, step=3.6, half=0.9,
                   low=N2O_END, high=N2O_GAS)
    c.text(p.at(1), "in the gas: 245", pos="above", color=PEROXIDE, gap=4)
    c.label(p.at(0), r"\mathrm{N_2O}", pos="above", gap=4)
    c.label(p.at(2), r"\mathrm{N_2 + \tfrac{1}{2}\,O_2}", pos="below", gap=4)
    p.rise(0, 2, r"\Delta H", x=8.9, pos="right", at=0.5)

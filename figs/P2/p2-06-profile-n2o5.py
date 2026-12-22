"""P2, Chapter 6, fig:fas-profile-n2o5. The hill of N2O5 and its two heights; the shape between them is drawn."""

from _p2_06 import EA, MARK, N2O5, NO2

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch

# Enthalpies of formation at 25 °C in kJ/mol, all gases (wagman1968, pages 61 and 62); O2 has 0.
FORMATION = {"N2O5": 11.3, "NO2": 33.18}
UP = 2 * FORMATION["NO2"] - FORMATION["N2O5"]
assert round(EA) == 103 and round(UP) == 55


@figure("p2-06-profile-n2o5", size=(WIDE, 2.7), kind="energy-profile",
        alt="An energy profile. N2O5 lies at zero. The curve climbs to a hill of 103 kilojoule per mole and falls to "
            "the products, 2 NO2 and half an O2, which lie 55 kilojoule per mole above the start.")
def profile_n2o5(c):
    p = ch.profile(c, (0, round(EA), round(UP)), source="daniels1921, wagman1968", height=4.6, step=3.0, half=0.8,
                   color=MARK)
    c.label(p.at(0), r"\mathrm{N_2O_5}", pos="above", color=N2O5, gap=4)
    c.label(p.at(2), r"\mathrm{2\,NO_2 + \tfrac{1}{2}\,O_2}", pos="below", color=NO2, gap=4)
    c.text((4.3, p.at(1)[1]), "only the two heights are measured", pos="right", color="muted", gap=0)
    p.rise(0, 1, r"E_\mathrm{a}", x=1.45, pos="left", at=0.72)
    p.rise(0, 2, r"\Delta H", x=7.6, pos="right", at=0.45)

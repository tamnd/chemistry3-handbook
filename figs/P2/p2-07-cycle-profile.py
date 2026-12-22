"""P2, Chapter 7, fig:cat-cycle-profile. The path with iodide has two hills and a valley. Drawn, not measured: only the first
height and the two ends come from data."""

from _p2_07 import HEAT, IODIDE, IODIDE_EA

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

END = round(2 * HEAT)                                  # kJ for 2 mol of peroxide
assert END == -189
VALLEY, SECOND = 5, 40                                 # kJ/mol, chosen for the drawing
assert VALLEY < SECOND < IODIDE_EA


@figure("p2-07-cycle-profile", size=(FULL, 3.0), kind="energy-profile",
        alt="An energy profile with two hills. It starts at two hydrogen peroxide molecules and iodide, climbs a hill of 56 "
            "kilojoule per mole, falls into a shallow valley with the hypoiodite ion, climbs a second and lower hill, and falls "
            "to the products, 189 kilojoule below the start.")
def cycle_profile(c):
    p = ch.profile(c, (0, IODIDE_EA, VALLEY, SECOND, END), source="sweeney2014 for the first hill; the valley and the second hill are drawn",
                   color=IODIDE, height=5.4, step=2.4, half=0.6, low=END, high=IODIDE_EA)
    c.label(p.at(0), r"\mathrm{I^- + 2\,H_2O_2}", pos="below", gap=5)
    c.label(p.at(2), r"\mathrm{IO^-}", pos="below", color=IODIDE, gap=5)
    c.label((p.at(4)[0] - 1.5, p.at(4)[1]), r"\mathrm{I^- + 2\,H_2O + O_2}", pos="above left", gap=5)
    c.text(p.at(1), "step 1: 56", pos="above", color=IODIDE, gap=4)
    c.text(p.at(3), "step 2", pos="above right", color=IODIDE, gap=3)
    c.text((p.at(2)[0], p.at(2)[1] - 0.95), "drawn, not measured", pos="below", color="muted", size="footnotesize")

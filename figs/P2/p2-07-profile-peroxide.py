"""P2, Chapter 7, fig:cat-profile-peroxide. Three hills to scale between the same start and the same end."""

from _p2_07 import CATALASE_EA, HEAT, IODIDE, IODIDE_EA, PEROXIDE, WATER_EA, YEAST

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

LOW, HIGH = round(HEAT), WATER_EA


@figure("p2-07-profile-peroxide", size=(FULL, 3.4), kind="energy-profile",
        alt="An energy profile with three hills between one start and one end. The end lies 95 kilojoule per mole below "
            "the start. The hill without a catalyst is 210 kilojoule per mole high, the one with iodide 56, and the one "
            "with catalase only 13.")
def profile_peroxide(c):
    kw = {"height": 6.2, "step": 3.6, "half": 0.9, "low": LOW, "high": HIGH}
    p = ch.profile(c, (0, WATER_EA, LOW), source="petersson2026, sweeney2014, milek2018, wagman1968", color=PEROXIDE, **kw)
    q = ch.profile(c, (0, IODIDE_EA, LOW), axes=False, color=IODIDE, dash="dashed", **kw)
    s = ch.profile(c, (0, round(CATALASE_EA), LOW), axes=False, color=YEAST, dash="dotted", **kw)
    c.text(p.at(1), "breaks alone: 210", pos="above", color=PEROXIDE, gap=4)
    c.text(q.at(1), "with iodide: 56", pos="above", color=IODIDE, gap=4)
    c.text((s.at(1)[0] - 0.8, s.at(1)[1]), "with catalase: 13", pos="below", color=YEAST, gap=16)
    c.label(p.at(0), r"\mathrm{H_2O_2}", pos="above", gap=4)
    c.label(p.at(2), r"\mathrm{H_2O + \tfrac{1}{2}\,O_2}", pos="below", gap=4)
    p.rise(0, 2, r"\Delta H", x=9.0, pos="right", at=0.5)

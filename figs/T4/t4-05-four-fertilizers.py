"""T4, Chapter 5: four solids that bring nitrogen, as particles and as a share"""

import math

from _t4_05 import chem, figure, FULL, GREY, NITROGEN, page, pt, rect, says, SHARE_N, tint, words

H = 3.5


@figure("t4-05-four-fertilizers", size=(FULL, H), kind="particles",
        alt="Four rows with particles and bars. Urea is one molecule and has 46.6 percent of nitrogen. Ammonium nitrate is an ammonium and a nitrate ion, 35.0 percent. Ammonium sulfate is two ammonium ions and a sulfate ion, 21.2 percent. Ammonium phosphate is two ammonium ions and a hydrogen phosphate ion, 21.2 percent.")
def f(c):
    page(c, FULL, H)
    t = 0.78
    d, h = t, t * 0.86
    slope = math.sqrt(3) / 2
    urea = [("C", 0, 0), ("O", 0, d), ("N", -d * slope, -d / 2), ("N", d * slope, -d / 2), ("H", -d * slope - h * slope, 0), ("H", -d * slope, -d / 2 - h), ("H", d * slope + h * slope, 0), ("H", d * slope, -d / 2 - h)]
    acid = [("P", 0, 0), ("O", d, 0), ("O", 0, d), ("O", -d, 0), ("O", 0, -d), ("H", d + h * 0.7, h * 0.7)]
    shapes = {"CH4N2O": urea, "HPO4^2-": acid}
    rows = [("urea", ["CH4N2O"], "CO(NH2)2"), ("ammonium nitrate", ["NH4+", "NO3-"], "NH4NO3"),
            ("ammonium sulfate", ["NH4+", "NH4+", "SO4^2-"], "(NH4)2SO4"), ("ammonium phosphate", ["NH4+", "NH4+", "HPO4^2-"], "(NH4)2HPO4")]
    for i, (name, parts, formula) in enumerate(rows):
        y = 7.45 - 1.75 * i
        words(c, 0.3, y + 0.24, name, pos="right")
        words(c, 0.3, y - 0.24, chem(formula), pos="right", colour="mutedtext")
        for k, part in enumerate(parts):
            pt.molecule(c, (4.6 + 1.32 * k + (0.7 if len(parts) == 1 else 0.33 if k == 2 else 0), y), part, r=0.3, shapes=shapes)
        share = SHARE_N[name]
        rect(c, 9.0, y - 0.28, 12.0, y + 0.28, colour=GREY, width=0.9, fill="#ffffff")
        rect(c, 9.0, y - 0.28, 9.0 + 3.0 * share, y + 0.28, colour=NITROGEN, width=0.9, fill=tint(NITROGEN, 0.45))
        words(c, 13.4, y, f"{100 * share:.1f} \\%", pos="left", colour=NITROGEN)
    words(c, 9.0, 8.4, "nitrogen in the mass", pos="right", colour="mutedtext")
    says(c, 13.3, 0.55, "computed from the formulas")

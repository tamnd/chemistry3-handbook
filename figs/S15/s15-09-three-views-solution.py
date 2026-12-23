"""S15, Chapter 9, fig:mlr-three-views-solution. Salt water with 0.400 mol/L in the three views."""

from _s15_09 import MARK, SALT, tumbler

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

C = 5.85 / SALT / 0.250
WATERS = (1000 - C * SALT) / 18.02 / (2 * C)       # water molecules for each ion, when a litre has a mass of about 1 kg and a little more
assert round(C, 3) == 0.400
assert 65 < WATERS < 75


@figure("s15-09-three-views-solution", size=(FULL, 2.5), panels=3, kind="three-views",
        alt="Salt water in three views. What you see: a glass with a clear liquid. What the particles do: two sodium ions and two chloride ions far apart, with water molecules between them. "
            "What the symbols say: Na+ (aq) and Cl- (aq), 0.400 mol/L of each.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.0)
    tumbler(see, 5.0, 2.4, 3.8, 5.0, 0.7)
    see.text((5.0, 1.2), "a clear liquid", pos="center")
    v = ch.box(do, 0.5, 2.0, 9.5, 8.4)
    ch.fill(do, v, {"H2O": 14, "Na+": 2, "Cl-": 2}, r=0.43, state="liquid", seed=19)
    do.text((5.0, 1.1), "ions in water", pos="center")
    symbols.label((5.0, 7.2), r"\mathrm{Na^+(aq)}", pos="center")
    symbols.label((5.0, 5.9), r"\mathrm{Cl^-(aq)}", pos="center")
    symbols.label((5.0, 3.9), rf"c = {C:.3f}\ \mathrm{{mol/L}}", pos="center", color=MARK)
    symbols.text((5.0, 1.2), "of each ion", pos="center")

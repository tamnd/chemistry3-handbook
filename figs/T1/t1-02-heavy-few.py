"""T1, Chapter 2, Section 3. Ten atoms of helium and two of neon: a sixth of the atoms, half of the mass."""

from _t1 import page, tint, words
from _t1_02 import bar

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

H = 2.35
HE, NE = 4.0026, 20.180
MIX = {"He": 10, "Ne": 2}
MOLE = MIX["Ne"] / 12
MASS = MIX["Ne"] * NE / (MIX["Ne"] * NE + MIX["He"] * HE)
assert (f"{10 * HE:.1f}", f"{2 * NE:.1f}", f"{100 * MOLE:.0f}", f"{100 * MASS:.0f}") == ("40.0", "40.4", "17", "50")
LIGHT, DARK = "#6B7280", "#1F6FB8"


@figure("t1-02-heavy-few", size=(FULL, H), kind="particles",
        alt="Left: a box with ten atoms of helium and two atoms of neon. Right: two bars. The upper one counts atoms: helium 83 percent, neon 17 percent. The lower one weighs them: helium 50 percent, neon 50 percent.")
def way(c):
    page(c, FULL, H)
    pt.box(c, 0.3, 1.0, 5.1, 5.7)
    rs = [0.52] * MIX["Ne"] + [0.38] * MIX["He"]
    for i, (r, (px, py, _)) in enumerate(zip(rs, pt.scatter([[(r, 0.0, 0.0)] for r in rs], (0.35, 1.05, 5.05, 5.65), seed=6, gap=0.1), strict=True)):
        c.circle((px, py), r, fill=tint(DARK if i < 2 else LIGHT, 0.65), color=DARK if i < 2 else LIGHT, width=1.1)
        words(c, px, py, "Ne" if i < 2 else "He")
    pt.not_to_scale(c, (2.7, 0.5))
    x, w = 5.9, 7.2
    words(c, x + w / 2, 5.45, "counted: shares of the atoms")
    bar(c, x, 4.15, w, 0.85, [(1 - MOLE, LIGHT, "10 He: 83 percent"), (MOLE, DARK, "17")])
    words(c, x + w / 2, 3.15, "weighed: shares of the mass")
    bar(c, x, 1.85, w, 0.85, [(1 - MASS, LIGHT, "He: 40.0 g"), (MASS, DARK, "2 Ne: 40.4 g")])
    words(c, x + w / 2, 0.95, "The grams are for 10 mol and 2 mol.", colour="mutedtext")

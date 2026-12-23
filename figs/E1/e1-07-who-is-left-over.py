"""E1, Chapter 7, fig:bak-who-is-left-over. Four units of baking soda with two, four and six hydrogen ions, after the reaction."""

from _e1_07 import swim

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

H = 2.95


def after(soda, acid):
    k = min(soda, acid)
    left = {"HCO3-": soda - k, "H+": acid - k, "H2O": k}
    ch.conserved({"HCO3-": soda, "H+": acid}, {**{s: n for s, n in left.items() if n}, "CO2": k})
    return {s: n for s, n in left.items() if n}, k


@figure("e1-07-who-is-left-over", size=(FULL, H), panels=3, kind="particles",
        alt="Three vessels after the reaction. Too little acid: two hydrogencarbonate ions are left and two carbon dioxide molecules are above the water. Right: four carbon "
            "dioxide molecules and nothing left. Too much acid: four carbon dioxide molecules and two hydrogen ions left.")
def who_is_left_over(*panels):
    for c, acid, name, words, seed in zip(panels, (2, 4, 6), ("too little acid", "right", "too much acid"), ("baking soda left", "nothing left", "acid left"), (3, 5, 8), strict=True):
        c.view(0, 6.0, 0, 9.6)
        left, k = after(4, acid)
        c.text((3, 9.2), name)
        swim(c, (0.25, 1.2, 5.75, 4.9), left, r=0.42, seed=seed, gap=0.2)
        ch.fill(c, ch.box(c, 0.25, 4.95, 5.75, 8.7), {"CO2": k}, r=0.42, seed=seed, gap=0.25)
        c.text((3, 0.55), words, color="mutedtext")

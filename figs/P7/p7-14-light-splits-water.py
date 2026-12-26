"""P7, Chapter 14, fig:abs-light-splits-water. Three invented solids beside the two couples of water, for a problem."""

from _p7 import STRUT, page
from _p7_14 import COUPLES, level, rung, say, solid

from chb.figlib import figure

SOLIDS = {"X": (-4.0, -6.2), "Y": (-4.2, -5.4), "Z": (-4.8, -7.2)}
H, O2 = level(COUPLES["H"]), level(COUPLES["O2"])
assert [(a > H, b < O2) for a, b in SOLIDS.values()] == [(True, True), (True, False), (False, True)] and round(1239.84 / 2.2) == 564


@figure("p7-14-light-splits-water", size=(4.24, 2.7), kind="graph",
        alt="Three invented solids with a gap, beside two dashed lines at -4.44 for hydrogen and -5.67 for oxygen with water, in electronvolts. X: empty levels from -4.0 up, full ones up to -6.2. Y: -4.2 and -5.4. Z: -4.8 and -7.2.")
def three(c):
    page(c, 4.24, 2.7)

    def y(e):
        return 5.85 + 1.2 * (e + 3.4)

    for k, (name, (a, b)) in enumerate(SOLIDS.items()):
        x = 0.8 + 2.4 * k
        solid(c, x, x + 1.4, y(-7.8), y(-3.4), y(a), y(b))
        c.text((x + 0.7, 6.4), STRUT + r"\textbf{" + name + "}")
        say(c, (x + 0.7, y(a) + 0.24), f"−{-a:.1f}", pos="center", gap=0)
        say(c, (x + 0.7, y(b) - 0.26), f"−{-b:.1f}", pos="center", gap=0)
    for e, words in ((H, r"$\mathrm{H^+}$, $\mathrm{H_2}$"), (O2, r"$\mathrm{O_2}$, $\mathrm{H_2O}$")):
        for p, q in ((0.3, 0.8), (2.2, 3.2), (4.6, 5.6), (7.0, 7.7)):
            rung(c, p, q, y(e), color="accent", width=1.2, dash="dashed")
        say(c, (7.7, y(e) + 0.2), words, color="accent", gap=2)
        say(c, (7.7, y(e) - 0.25), f"−{-e:.2f} eV", color="accent", gap=2)

"""P7, Chapter 14, fig:abs-check-can-it-reduce. Three invented solids beside two couples, for a question."""

from _p7 import STRUT, page
from _p7_14 import COUPLES, level, rung, say, solid

from chb.figlib import FULL, figure

SOLIDS = {"A": (-4.1, -6.0), "B": (-4.6, -6.8), "C": (-5.0, -7.4)}
H, CU = level(COUPLES["H"]), level(COUPLES["Cu"])
assert [(a > H, a > CU) for a, _ in SOLIDS.values()] == [(True, True), (False, True), (False, False)]


@figure("p7-14-check-can-it-reduce", size=(FULL, 2.75), kind="graph",
        alt="Three invented solids with a gap, beside two lines at -4.44 for hydrogen and -4.78 for copper, in electronvolts. A: empty levels from -4.1 up, full ones up to -6.0. B: -4.6 and -6.8. C: -5.0 and -7.4.")
def three(c):
    page(c, FULL, 2.75)

    def y(e):
        return 5.95 + 1.22 * (e + 3.5)

    c.arrow((1.6, y(-8.0)), (1.6, y(-3.4)), width=0.9)
    for e in (-8, -7, -6, -5, -4):
        c.segment((1.5, y(e)), (1.6, y(e)), width=0.7)
        say(c, (1.5, y(e)), f"−{-e}", pos="left", gap=2)
    say(c, (1.05, 6.5), "eV", gap=0)
    for k, (name, (a, b)) in enumerate(SOLIDS.items()):
        x = 2.7 + 2.9 * k
        solid(c, x, x + 1.5, y(-8.0), y(-3.5), y(a), y(b))
        c.text((x + 0.75, 6.5), STRUT + r"\textbf{" + name + "}")
        say(c, (x + 0.75, y(a) + 0.24), f"−{-a:.1f}", pos="center", gap=0)
        say(c, (x + 0.75, y(b) - 0.26), f"−{-b:.1f}", pos="center", gap=0)
    for e, words, up in ((H, r"$\mathrm{H^+}$, $\mathrm{H_2}$: −4.44", 0.1), (CU, r"$\mathrm{Cu^{2+}}$, Cu: −4.78", -0.1)):
        for p, q in ((1.6, 2.7), (4.2, 5.6), (7.1, 8.5), (10.0, 10.5)):
            rung(c, p, q, y(e), color="accent", width=1.2)
        say(c, (10.5, y(e) + up), words, color="accent", gap=2)

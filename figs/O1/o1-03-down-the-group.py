"""O1, Chapter 3, fig:whe-down. Three pairs of acids: the same place, and an atom one row lower."""

from _o1_03 import page, pka, words
from _o1_numbers import PKA

from chb.figlib import FULL, figure

COLOURS = "real"
S, CL = "#B45309", "#0F6868"
HF = 3.16                          # P2, Chapter 8
PAIRS = [("ethanol", r"$\mathrm{CH_3CH_2OH}$", pka("ethanol"), "ethanethiol", r"$\mathrm{CH_3CH_2SH}$", pka("ethanethiol")),
         ("phenol", r"$\mathrm{C_6H_5OH}$", pka("phenol"), "benzenethiol", r"$\mathrm{C_6H_5SH}$", pka("benzenethiol")),
         ("hydrogen fluoride", r"$\mathrm{HF}$", HF, "hydrogen chloride", r"$\mathrm{HCl}$", PKA["hydrogen chloride"][0])]
assert all(p[2] > p[5] for p in PAIRS)


@figure("o1-03-down-the-group", size=(FULL, 2.45), kind="graph",
        alt="Three lines on a pKa scale from -8 to 17. Ethanol 15.9 and ethanethiol 10.6, phenol 10.0 and benzenethiol 6.6, hydrogen fluoride 3.2 and hydrogen "
            "chloride -7. Each arrow goes from the acid with oxygen or fluorine to the left, to the acid with sulfur or chlorine.")
def down(c):
    page(c, FULL, 2.45)
    def at(v):
        return 0.6 + (v + 8) * 0.48
    y0 = 0.95
    c.segment((at(-8), y0), (at(17), y0), color="ink", width=0.9)
    for v in range(-5, 16, 5):
        c.segment((at(v), y0), (at(v), y0 - 0.12), color="ink", width=0.8)
        words(c, at(v), y0 - 0.38, f"${v}$")
    words(c, at(17) + 0.1, y0 - 0.38, r"$\mathrm{p}K_\mathrm{a}$", "ink", "left")
    for k, (_, f, v, _, g, w) in enumerate(PAIRS):
        y = 5.35 - 1.55 * k
        c.path([(at(v) - 0.14, y), (at(w) + 0.16, y)], color="muted", width=1.0, arrow="->")
        for x, t, col in ((v, f, "ink"), (w, g, S if k < 2 else CL)):
            c.circle((at(x), y), 0.12, fill=col, color="white", width=0.6)
            words(c, at(x), y + 0.42, t, col)
            words(c, at(x), y - 0.38, f"${x:.0f}$" if x < 0 else f"${x:.1f}$", col)

"""P3, Chapter 12, fig:ext-solution-or-gas. One flask, two standard states."""

import math

from _p3_12 import GIBBS, LEFT, RT, constant, grid, page, words

from chb.figlib import FULL, figure

COLOURS = "real"
V = 0.0831446 * 298.15                                       # litres for one mole at 1 bar
KP = constant(4.73, 298.15)
KC = KP / V
QP, QC = 0.5, 0.5 / V
D = [4.73 + RT * math.log(QP), -RT * math.log(KC) + RT * math.log(QC)]
assert round(KP, 3) == 0.148 and round(KC, 4) == 0.0060
assert abs(D[0] - D[1]) < 1e-9 and round(D[0], 1) == 3.0 and round(-RT * math.log(KC), 1) == 12.7
ROWS = (("standard state", "1 bar", "1 mol/L"), ("$\\Delta G^\\circ$ in kJ/mol", "$+4.73$", "$+12.7$"), ("$K$", "0.148", "0.0060"),
        ("$Q_\\mathrm{r}$ for 0.5 bar of each", "0.50", "0.0202"), ("$\\Delta G$ in kJ/mol", "$+3.0$", "$+3.0$"), ("which way", "to the left", "to the left"))
assert round(QC, 4) == 0.0202


@figure("p3-12-solution-or-gas", size=(FULL, 2.35), kind="drawing",
        alt="A table with two columns for the standard states 1 bar and 1 mol/L. The standard Gibbs energy is 4.73 and 12.7 kJ/mol, the constant "
            "0.148 and 0.0060, the quotient 0.50 and 0.0202. The Gibbs energy of the reaction is plus 3.0 in both columns, and both say to the left.")
def solution_or_gas(c):
    page(c, FULL, 2.35)
    ys = grid(c, 0.3, 5.75, (4.7, 2.7, 2.7), ROWS, row=0.88, colours={1: LEFT, 2: "#A8601C"}, align=["left", "center", "center"])
    for a, b, t, colour in ((0, 3, "differ", "mutedtext"), (4, 5, "agree", GIBBS)):
        y0, y1 = ys[a] + 0.34, ys[b] - 0.34
        c.path([(10.55, y0), (10.75, y0), (10.75, y1), (10.55, y1)], color="muted" if colour == "mutedtext" else colour, width=1.1)
        words(c, (10.75, (y0 + y1) / 2), t, pos="right", color=colour, gap=5)

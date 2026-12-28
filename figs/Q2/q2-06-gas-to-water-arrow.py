"""Q2, Chapter 6, fig:ens-cycle. A cycle between gas and water with both standard states."""

from _q2_06 import FULL, GREY, HYBRID, SMALL, TURN, figure, page, rect, words

H = 3.0


@figure("q2-06-gas-to-water-arrow", size=(FULL, H), kind="drawing",
        alt="Three rows. Above, A and B go to AB in the gas at 1 bar. An arrow leads down to the gas at 1 mole per litre: 7.96 kilojoules per mole for each gas. From there an arrow leads down to water at 1 mole per litre: the energy "
            "of solvation of each. Below, A and B go to AB in water.")
def f(c):
    page(c, H)
    rows = ((6.4, "gas, 1 bar", None), (3.9, "gas, 1 mol/L", TURN), (1.4, "water, 1 mol/L", HYBRID))
    for y, s, color in rows:
        words(c, 0.2, y, s, pos="right", color=color or "ink")
        for x, t in ((4.7, "A + B"), (11.3, "AB")):
            rect(c, x - 1.0, y - 0.4, x + 1.0, y + 0.4, color=color or "ink", fill=color or GREY, k=0.9)
            words(c, x, y, t)
        c.arrow((5.95, y), (10.05, y), width=1.5, color=color or "ink")
    words(c, 8.0, 6.75, r"$\Delta G^\circ$ of the output")
    words(c, 8.0, 4.25, r"$\Delta G^\circ - 7.96$ kJ/mol", color=TURN)
    words(c, 8.0, 1.75, "what the chemist wants", color=HYBRID)
    for x, n in ((4.7, "2"), (11.3, "1")):
        c.arrow((x, 5.9), (x, 4.4), width=1.4, color=TURN)
        words(c, x + 0.15, 5.15, rf"$+{n}\times7.96$", pos="right", color=TURN, size=SMALL)
        c.arrow((x, 3.4), (x, 1.9), width=1.4, color=HYBRID)
        words(c, x + 0.15, 2.65, "solvation", pos="right", color=HYBRID, size=SMALL)
    words(c, 6.73, 0.35, "the energy of solvation has the same standard state on both sides, 1 mol/L", size=SMALL, color=GREY)

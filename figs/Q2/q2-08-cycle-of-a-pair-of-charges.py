"""Q2, Chapter 8, fig:sur-cycle. Methanol gives a proton away in water, by the way through the gas."""
from _q2_08 import BAD, FULL, GOOD, HYBRID, INK, box, figure, lines, page, sea


@figure("q2-08-cycle-of-a-pair-of-charges", size=(FULL, 3.0), kind="energy-profile",
        alt="A square of four boxes. Upper row, the gas: methanol on the left, a methoxide ion and a proton on the right, with an arrow of plus 1581 kJ/mol between them. Lower row, on a blue ground, the same in water, with an arrow of plus 88. A step down of minus 21 with an error of 3 at methanol, and a step down of minus 1514 at the two ions, with an error of 17 at methoxide.")
def chart(c):
    page(c, FULL, 3.0)
    sea(c, 0.05, 0.1, 13.4, 2.6)
    lines(c, 0.3, 7.2, "gas, 1 mol/L", pos="right", color="muted")
    lines(c, 0.3, 0.55, "water, 1 mol/L", pos="right", color="muted")
    for y in (6.0, 1.75):
        box(c, 0.9, y - 0.45, 3.9, y + 0.45, r"$\mathrm{CH_3OH}$")
        box(c, 8.0, y - 0.45, 10.6, y + 0.45, r"$\mathrm{CH_3O^-}$", color=BAD)
        box(c, 11.2, y - 0.45, 12.9, y + 0.45, r"$\mathrm{H^+}$", color=HYBRID)
        lines(c, 10.9, y, "+")
    c.arrow((4.1, 6.0), (7.8, 6.0), color=INK, width=1.6)
    lines(c, 5.95, 6.4, "+1581")
    c.arrow((4.1, 1.75), (7.8, 1.75), color=INK, width=1.6)
    lines(c, 5.95, 2.15, "+88")
    for x, col in ((2.4, GOOD), (9.3, BAD), (12.05, HYBRID)):
        c.arrow((x, 5.4), (x, 2.35), color=col, width=1.8)
    lines(c, 2.6, 4.2, "−21", "error 3", pos="right", color=GOOD, step=0.5)
    lines(c, 9.1, 4.2, "computed:", "error 17", pos="left", color=BAD, step=0.5)
    lines(c, 11.85, 4.2, "from", "a table", pos="left", color=HYBRID, step=0.5)
    lines(c, 10.65, 3.05, "together −1514", color=INK)
    lines(c, 5.95, 0.55, "all numbers in kJ/mol", size="footnotesize", color="muted")

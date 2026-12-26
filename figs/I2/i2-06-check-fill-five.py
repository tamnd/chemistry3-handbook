"""I2, Chapter 6, fig:spn-check-five. Two empty boards for five electrons."""

from _i2_06 import GAP, page, panel, say, seats
from chb.figlib import FULL, figure


@figure("i2-06-check-fill-five", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="Two boards with three low and two high places, all empty. A: iron(III) with six water molecules, gap 14,300 per centimetre. B: iron(III) with six cyanide, gap 35,000 per centimetre, with the upper places further up.")
def check_fill_five(c):
    page(c, FULL, 1.9)
    for x0, letter, words, name, rise in ((0.1, "A", r"\mathrm{[Fe(H_2O)_6]^{3+}}", "[Fe(H2O)6]3+", 1.05), (6.8, "B", r"\mathrm{[Fe(CN)_6]^{3-}}", "[Fe(CN)6]3-", 2.5)):
        panel(c, x0, 0.1, x0 + 6.55, 4.7)
        say(c, x0 + 0.35, 4.3, letter, bold=True, pos="right")
        c.label((x0 + 1.55, 3.0), words, pos="center", gap=0)
        say(c, x0 + 1.55, 2.4, f"gap {GAP[name][0]:,} cm⁻¹", small=True)
        say(c, x0 + 1.55, 1.9, "five d electrons", small=True)
        seats(c, x0 + 4.7, 0.6, (["", "", ""], ["", ""]), w=0.7, gap=rise)

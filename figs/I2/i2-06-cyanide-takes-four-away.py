"""I2, Chapter 6, fig:spn-cyanide. Iron(III) in two salts: five single electrons with water, one with cyanide."""

from _i2_06 import (
    ALUM,
    CYAN,
    GAP,
    MAGNETS,
    MOMENTS,
    fill,
    page,
    panel,
    say,
    seats,
    spin_only,
)
from chb.figlib import FULL, figure


@figure("i2-06-cyanide-takes-four-away", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="Iron(III) in two salts. With six water molecules and a gap of 14,300 per centimetre there are five single electrons, spin only gives 5.92 and 5.89 is measured. With six cyanide and a gap of 35,000 there is one single electron, spin "
            "only gives 1.73 and 2.40 is measured.")
def cyanide_takes_four_away(c):
    page(c, FULL, 2.45)
    for x0, spin, name, words, salt, rise in ((0.1, "high", "[Fe(H2O)6]3+", r"\mathrm{[Fe(H_2O)_6]^{3+}}", ALUM, 1.3), (6.8, "low", "[Fe(CN)6]3-", r"\mathrm{[Fe(CN)_6]^{3-}}", CYAN, 3.18)):
        panel(c, x0, 0.1, x0 + 6.55, 6.1)
        seats(c, x0 + 1.55, 1.1, fill(5, spin), w=0.75, gap=rise)
        x = x0 + 3.1
        c.label((x, 5.3), words, pos="right", gap=0)
        n = MAGNETS[salt][1]
        for y, one in ((4.6, f"gap {GAP[name][0]:,} cm⁻¹"), (3.6, f"{n} single electron{'s' * (n > 1)}"), (2.95, f"spin only: {spin_only(n):.2f}")):
            say(c, x, y, one, pos="right")
        say(c, x, 2.3, f"measured: {MOMENTS[salt][-1]:.2f}", pos="right", bold=True)
        say(c, x, 1.65, f"at {MAGNETS[salt][3][-1][0]:.0f} K", pos="right", hue="muted")

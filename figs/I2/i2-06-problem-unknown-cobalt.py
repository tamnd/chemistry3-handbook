"""I2, Chapter 6, fig:spn-problem-cobalt. A cobalt salt: three numbers and two ways to fill seven electrons."""

from _i2_06 import MAGNETS, TWIN, fill, page, say, seats
from chb.figlib import FULL, figure


@figure("i2-06-problem-unknown-cobalt", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="A cobalt salt with 24.6 millionths of a cubic centimetre per gram at 301 kelvin, 395 grams per mole and minus 195 for the closed shells. Beside it, two fillings of seven electrons: P with three single electrons, Q with one.")
def problem_unknown_cobalt(c):
    page(c, FULL, 1.95)
    mass, _, closed, rows = MAGNETS[TWIN["Co"]]
    say(c, 0.3, 4.2, "a salt of cobalt(II)", pos="right", bold=True)
    c.label((0.3, 3.4), rf"\chi_\mathrm{{g}} = {rows[-1][1]}\times10^{{-6}}\ \mathrm{{cm^3/g}}", pos="right", gap=0)
    say(c, 0.3, 2.7, f"at {rows[-1][0]:.0f} K", pos="right")
    say(c, 0.3, 2.0, f"{mass:.0f} g for one mole of cobalt", pos="right")
    say(c, 0.3, 1.3, "closed shells", pos="right")
    c.label((2.65, 1.3), rf"{{{closed}}}\times10^{{-6}}\ \mathrm{{cm^3/mol}}", pos="right", gap=0)
    for x, letter, spin, rise in ((8.1, "P", "high", 1.2), (11.8, "Q", "low", 2.4)):
        seats(c, x, 0.7, fill(7, spin), w=0.75, gap=rise)
        say(c, x - 1.35, 4.2, letter, bold=True)

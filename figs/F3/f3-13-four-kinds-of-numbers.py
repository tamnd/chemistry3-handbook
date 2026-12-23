"""F3, Chapter 13, fig:con-four-kinds-of-numbers. Four kinds of numbers in a table, with one example of each and what you must write beside it."""

from _f3_13 import CONST, DOUBT, FIXED, OTHER, READ, tint

from chb.figlib import FULL, figure

assert (CONST["g_n"]["value"], CONST["G"]["value"], CONST["G"]["uncertainty"]) == ("9.80665", "6.67430e-11", "0.00015e-11")
assert str(CONST["N_A"]["value"]) == "6.02214076e23"
# The densities of water are those of the text of section 13.6 (NIST): 0.9982 g/mL at 20 degrees and 0.9957 at 30.
KINDS = [("exact by", "definition", r"N_\mathrm{A}", "6.02214076", "× 10²³ per mol", "nothing", "", FIXED),
         ("agreed", "upon", r"g_\mathrm{n}", "9.80665", "m/s²", "the word", "“standard”", OTHER),
         ("measured, the", "same everywhere", "G", "6.67430(15)", "× 10⁻¹¹ m³/(kg s²)", "the year", "of the table", READ),
         ("measured, not the", "same everywhere", r"\rho", "0.9982 g/mL", "0.9957 g/mL", "the conditions:", "20 °C or 30 °C", DOUBT)]


@figure("f3-13-four-kinds-of-numbers", size=(FULL, 2.35), kind="drawing",
        alt="Four cards side by side. The Avogadro constant is exact by definition and needs nothing beside it. The standard acceleration is agreed upon and needs the word "
            "standard. The constant of gravitation is measured, has two digits in brackets, and needs the year of the table. The density of water has two values, and needs its temperature.")
def four_kinds_of_numbers(c):
    w, gap = 3.2, 0.18
    for k, (one, two, sign, value, more, write, what, colour) in enumerate(KINDS):
        x, m = k * (w + gap), k * (w + gap) + w / 2
        c.rounded_rect(x, 1.75, x + w, 5.9, 0.15, fill="white", color=colour, width=1.0)
        c.polygon([(x + 0.03, 4.75), (x + w - 0.03, 4.75), (x + w - 0.03, 5.75), (x + w - 0.13, 5.87), (x + 0.13, 5.87), (x + 0.03, 5.75)], fill=tint(colour, 0.8), color="none", width=0)
        c.text((m, 5.55), one, pos="center", color=colour)
        c.text((m, 5.05), two, pos="center", color=colour)
        c.label((m, 3.95), sign, pos="center", size="large")
        c.text((m, 3.0), value, pos="center")
        c.text((m, 2.4), more, pos="center")
        c.arrow((m, 1.25), (m, 1.68), color=colour, width=0.9)
        c.text((m, 0.85), write, pos="center", color=colour)
        c.text((m, 0.33), what, pos="center", color=colour)

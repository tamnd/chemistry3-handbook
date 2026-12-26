"""P7, Chapter 6, fig:ent-how-sure. Four quantities with their uncertainty, in units and in percent."""

from _p7 import STRUT, page
from _p7_06 import FOUR, bar, minus

from chb.figlib import FULL, figure, tint

ROWS = ((r"$\Delta G^\circ$", "height", 0.02, ".2f", "kJ/mol"), (r"$\Delta H^\circ$", "sum", 0.2, ".1f", "kJ/mol"), (r"$\Delta S^\circ$", "slope", 0.5, ".1f", "J/(K mol)"), (r"$\Delta C_p^\circ$", "bend", 15, ".0f", "J/(K mol)"))
VALUES = (FOUR[0], FOUR[2], FOUR[1], FOUR[3])
PART = [100 * r[2] / abs(v) for r, v in zip(ROWS, VALUES, strict=True)]
assert [round(p, 1) for p in PART] == [0.1, 0.5, 0.8, 9.2]


@figure("p7-06-how-sure", size=(FULL, 2.3), kind="graph",
        alt="Four rows with bars. Gibbs energy -21.46 with 0.02 kilojoules for each mole, 0.1 percent. Heat -39.9 with 0.2, 0.5 percent. Entropy -62.0 with 0.5 joules for each kelvin and mole, "
            "0.8 percent. Heat capacity -162 with 15, 9 percent.")
def sure(c):
    page(c, FULL, 2.3)
    c.text((8.0, 5.3), STRUT + "uncertainty in percent", pos="right", gap=0, color="mutedtext")
    for k, ((sign, word, d, form, unit), v, p) in enumerate(zip(ROWS, VALUES, PART, strict=True)):
        y = 4.2 - 1.15 * k
        c.text((0.75, y + 0.25), sign)
        c.text((1.4, y + 0.25), STRUT + word, pos="right", gap=0, color="mutedtext")
        c.text((2.9, y + 0.25), STRUT + f"{minus(v, form)} ± {d:g} {unit}", pos="right", gap=0)
        bar(c, 8.0, y, 8.0 + 0.42 * p, y + 0.5, "accent", tint("accent", 0.5))
        c.text((8.0 + 0.42 * p, y + 0.25), STRUT + (f"{p:.1f}" if p < 5 else f"{p:.0f}"), pos="right", gap=5)
    c.segment((8.0, 0.6), (8.0, 4.9), width=0.9)

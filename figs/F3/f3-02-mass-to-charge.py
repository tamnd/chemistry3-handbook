"""F3, Chapter 2, fig:usi-mass-to-charge. Forty milligrams of calcium, sodium and hydrogencarbonate as ions and as charges."""

from _f3_02 import CE, CHARGE, COUNT, GOOD, MOLAR, POINT, tint

from chb.figlib import FULL, figure

IONS = (("Ca", GOOD, "2+", "1.00", "2.00"), ("Na", COUNT, "+", "1.74", "1.74"), ("HCO3", POINT, "−", "0.66", "0.66"))
for key, *_, n, q in IONS:
    assert f"{40 / MOLAR[key]:.2f} {40 / MOLAR[key] * CHARGE[key]:.2f}" == f"{n} {q}"


@figure("f3-02-mass-to-charge", size=(FULL, 1.75), kind="particles",
        alt="Three rows. Forty milligrams of calcium are 10 discs with two charges each: 1.00 millimole and 2.00 milliequivalents. Forty "
            "milligrams of sodium are 17 discs with one charge: 1.74 and 1.74. Forty milligrams of hydrogencarbonate are 7 discs with one "
            "negative charge: 0.66 and 0.66.")
def mass_to_charge(c):
    for k, (key, colour, sign, n, q) in enumerate(IONS):
        y = -1.05 * k
        c.label((-0.7, y), CE[key], pos="left", gap=0, color=colour)
        for j in range(round(400 / MOLAR[key])):
            c.circle((0.72 * j, y), 0.33, color=colour, width=0.7, fill=tint(colour, 0.75))
            c.text((0.72 * j, y), sign, pos="center", color=colour, size="scriptsize")
        c.text((14.1, y), n, pos="left", gap=0, color=colour)
        c.text((16.3, y), q, pos="left", gap=0, color=colour)
    c.text((-0.7, 0.95), "40 mg of", pos="left", gap=0)
    c.text((14.3, 0.95), "mmol", pos="left", gap=0)
    c.text((16.4, 0.95), "meq", pos="left", gap=0)

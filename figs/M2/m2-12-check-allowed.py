"""Three pairs of solids and what they could give, with the Gibbs energies of formation at 25 degrees."""

from _m2_making import *

ROWS = ((("MgO", "-569.3"), ("SiO_2", "-856.3"), (("MgSiO_3", "-1458.3"),)),
        (("Al_2O_3", "-1582.3"), ("SiO_2", "-856.3"), (("Al_2SiO_5", "-2443.1"),)),
        (("CaCO_3", "-1128.5"), ("SiO_2", "-856.3"), (("CaSiO_3", "-1549.0"), ("CO_2", "-394.4"))))


@figure("m2-12-check-allowed", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Three rows with Gibbs energies of formation in kilojoules per mole. MgO, minus 569.3, and SiO2, minus 856.3, could give MgSiO3, minus 1458.3. Al2O3, minus 1582.3, and SiO2, minus 856.3, could give Al2SiO5, minus 2443.1. CaCO3, minus 1128.5, and SiO2, minus 856.3, could give CaSiO3, minus 1549.0, and CO2, minus 394.4.")
def allowed(c):
    page(c, FULL, 2.35)
    words(c, 13.3, 5.6, "Gibbs energies of formation at 25 °C, in kJ/mol", "left", "mutedtext")
    for k, (a, b, out) in enumerate(ROWS):
        y = 4.35 - 1.65 * k
        x = 1.5
        for j, (name, value) in enumerate((a, b, *out)):
            ink = (MGO, ALO, SPI, GREY)[j]
            c.rounded_rect(x - 1.15, y - 0.62, x + 1.15, y + 0.62, 0.12, fill=tint(ink, 0.9), color=ink, width=1.0)
            c.text((x, y + 0.24), r"$\mathrm{" + name + "}$")
            c.text((x, y - 0.27), "$" + value + "$", color="mutedtext")
            if j == 0 or (j == 2 and len(out) == 2):
                words(c, x + 1.42, y, "+")
                x += 2.84
            elif j == 1:
                c.arrow((x + 1.35, y), (x + 2.55, y), color="ink", width=1.4)
                words(c, x + 1.95, y + 0.3, "?")
                x += 3.9

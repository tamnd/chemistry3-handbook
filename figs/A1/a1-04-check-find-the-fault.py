"""A1, Chapter 4, fig:spc-check-fault. Four balances of charge, each with one fault."""

from _a1_04 import GREY, STRUT, page

from chb.figlib import FULL, figure

H, OH = r"[\mathrm{H_3O^+}]", r"[\mathrm{OH^-}]"
ROWS = (("A", "citric acid", H + r" = [\mathrm{H_2Cit^-}] + [\mathrm{HCit^{2-}}] + 3\,[\mathrm{Cit^{3-}}] + " + OH),
        ("B", "baking soda", r"[\mathrm{Na^+}] + " + H + r" = [\mathrm{CO_2}] + [\mathrm{HCO_3^-}] + 2\,[\mathrm{CO_3^{2-}}] + " + OH),
        ("C", "ammonium chloride", r"[\mathrm{NH_4^+}] + " + H + " = " + OH),
        ("D", "calcium chloride", r"[\mathrm{Ca^{2+}}] + " + H + r" = 2\,[\mathrm{Cl^-}] + " + OH))


@figure("a1-04-check-find-the-fault", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="A, citric acid: H3O+ = H2Cit- + HCit2- + 3 Cit3- + OH-. B, baking soda: Na+ + H3O+ = CO2 + HCO3- + 2 CO3(2-) + OH-. C, ammonium chloride: NH4+ + H3O+ = "
            "OH-. D, calcium chloride: Ca2+ + H3O+ = 2 Cl- + OH-.")
def rows(c):
    page(c, FULL, 2.0)
    for k, (letter, name, line) in enumerate(ROWS):
        y = 4.4 - 1.22 * k
        c.polygon([(0.1, y - 0.52), (13.36, y - 0.52), (13.36, y + 0.52), (0.1, y + 0.52)], fill="#F6F7F9", color="light", width=0.6)
        c.text((0.5, y), STRUT + letter, size="large")
        c.text((1.0, y), STRUT + name, pos="right", color=GREY)
        c.text((4.35, y), f"${line}$", pos="right")

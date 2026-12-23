"""S15, Chapter 6, fig:lou-milestone-sum. The sum for five grams of baking soda in three lines, with the units."""

from _s15 import MARK, STRUT, page
from _s15_06 import M

from chb.figlib import FULL, figure, tint

n = 5.0 / M["NaHCO3"]
assert f"{M['NaHCO3']:.2f}" == "84.01" and f"{M['CO2']:.2f}" == "44.01" and f"{n:.4f}" == "0.0595" and f"{0.0595 * 44.01:.1f}" == "2.6"
SODA, GAS = r"\mathrm{NaHCO_3}", r"\mathrm{CO_2}"
LINES = (("grams to moles", rf"5.0\ \mathrm{{g}}\ {SODA} \times \frac{{1\ \mathrm{{mol}}\ {SODA}}}{{84.01\ \mathrm{{g}}\ {SODA}}} = 0.0595\ \mathrm{{mol}}\ {SODA}"),
         ("moles to moles", rf"0.0595\ \mathrm{{mol}}\ {SODA} \times \frac{{1\ \mathrm{{mol}}\ {GAS}}}{{1\ \mathrm{{mol}}\ {SODA}}} = 0.0595\ \mathrm{{mol}}\ {GAS}"),
         ("moles to grams", rf"0.0595\ \mathrm{{mol}}\ {GAS} \times \frac{{44.01\ \mathrm{{g}}\ {GAS}}}{{1\ \mathrm{{mol}}\ {GAS}}} = 2.6\ \mathrm{{g}}\ {GAS}"))


@figure("s15-06-milestone-sum", size=(FULL, 2.15), kind="drawing",
        alt="Three lines. Grams to moles: 5.0 g of NaHCO3 times 1 mol over 84.01 g is 0.0595 mol of NaHCO3. Moles to moles: times 1 mol of CO2 over 1 mol of NaHCO3 is 0.0595 mol of CO2. "
            "Moles to grams: times 44.01 g over 1 mol is 2.6 g of CO2.")
def f(c):
    page(c, FULL, 2.15)
    for k, (name, t) in enumerate(LINES):
        y = 4.55 - 1.78 * k
        c.rounded_rect(0.2, y - 0.8, 3.1, y + 0.8, 0.12, color=MARK, width=0.9, fill=tint(MARK, 0.9))
        c.text((1.65, y + 0.25), STRUT + f"step {k + 1}", color=MARK)
        c.text((1.65, y - 0.22), STRUT + name)
        c.label((8.3, y), t, pos="center", box=(9.6, 0.95))

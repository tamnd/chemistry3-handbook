"""S14, Chapter 12, fig:des-ten-unknowns. The ten cards of the data lab as one table, without names."""

from _s14_12 import degrees, page, table, unknowns

from chb.figlib import FULL, figure

GAS = {"boils": "", "breaks up": "breaks up"}


@figure("s14-12-ten-unknowns", size=(FULL, 2.6), kind="drawing",
        alt="A table with ten rows, A to J, and the measured values: where each substance melts and boils in degrees Celsius, its density, whether water dissolves it, and whether the "
            "dry solid and the melt conduct. A question mark stands where no measurement was found.")
def ten(c):
    page(c, FULL, 2.6)
    rows = []
    for r in unknowns():
        gas = degrees(r["gas_C"]) if r["gas_C"] is not None else "breaks up"
        rows.append([r["card"], degrees(r["melts_C"]), gas, f"${float(r['density_g_cm3']):.2f}$", r["in_water"], r["solid_conducts"],
                     "?" if r["liquid_conducts"] == "not found" else r["liquid_conducts"]])
    heads = ["", "melts, °C", "boils, °C", "g/cm³", "in water", "dry solid", "melt"]
    table(c, 0.1, 6.45, [0.9, 2.0, 2.15, 1.75, 1.95, 2.25, 2.26], rows, heads, 0.565, 0.6)

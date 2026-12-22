"""F4, Chapter 1, fig:nam-bars. The sodium in 5.0 g of three sodas and the carbon dioxide that they give with enough acid."""

from _f4_names import COUNT, MARK, SODAS, STRUT, gas, page, sodium, tint

from chb.figlib import FULL, figure

MASS = 5.0
NA_IN = {n: sodium(n, MASS) for n in SODAS}
CO2 = {n: gas(n, MASS) for n in SODAS}
assert [f"{v:.2f}" for v in NA_IN.values()] == ["1.37", "2.17", "0.80"]
assert [f"{v:.2f}" for v in CO2.values()] == ["2.62", "2.08", "0.77"]


@figure("f4-01-soda-bars", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Bars for 5.0 grams of three sodas. Sodium inside: baking soda 1.37 g, washing soda 2.17 g, its crystals 0.80 g. Carbon "
            "dioxide with enough acid: baking soda 2.62 g, washing soda 2.08 g, its crystals 0.77 g.")
def soda_bars(c):
    page(c, FULL, 2.3)
    k = 1.4
    for left, values, colour, words in ((2.75, NA_IN, MARK, "sodium inside, in g"), (8.45, CO2, COUNT, "gas with enough acid, in g")):
        c.segment((left, 0.55), (left, 4.7), color="muted", width=0.8)
        c.text((left, 5.15), STRUT + words, pos="right", gap=0, color=colour)
        for i, (name, v) in enumerate(values.items()):
            y = 3.65 - 1.4 * i
            c.polygon([(left, y), (left + k * v, y), (left + k * v, y + 0.75), (left, y + 0.75)], fill=tint(colour, 0.65), color=colour, width=0.9)
            c.text((left + k * v + 0.12, y + 0.375), STRUT + f"{v:.2f}", pos="right", gap=0)
            if left < 5:
                c.text((2.5, y + 0.375), STRUT + name, pos="left", gap=0)

"""T4, Chapter 9, fig:crk-one-tonne-of-ethene. The account of one tonne: the least from the equation, and the real numbers."""

from _t4_09 import BTU, FULL, figure, page, says, standard, tonne, words

H = 2.7
MOL = 1e6 / 28.054
assert round(MOL * 30.07e-6, 2) == 1.07 and round(MOL * 2.016e-3) == 72 and round(MOL * standard("ethene")[0] / 1e6, 1) == 4.9 and BTU > 0
assert round(MOL * standard("ethene")[0] / 802.3 * 44.01e-6, 2) == 0.27


@figure("t4-09-one-tonne-of-ethene", size=(FULL, H), kind="drawing",
        alt="Two accounts for one tonne of ethene. The least: 1.07 tonnes of ethane in, 72 kilograms of hydrogen out, 4.9 gigajoules of heat and 0.27 "
            "tonnes of carbon dioxide if methane is burned for it. The real one: 1.3 tonnes of ethane or 3.2 tonnes of naphtha in, 1 to 1.6 tonnes of "
            "carbon dioxide out, 18.9 gigajoules of energy in and 14.1 out again.")
def views(c):
    page(c, FULL, H)
    words(c, 3.4, 6.3, "the least")
    words(c, 9.95, 6.3, "real plants")
    tonne(c, 3.4, 5.95, "ethene", goes_in=[("ethane", "1.07 t")], out=[("hydrogen", "72 kg"), ("carbon dioxide", "0.27 t")], heat="4.9 GJ for the reaction", w=6.1)
    tonne(c, 9.95, 5.95, "ethene", goes_in=[("ethane", "1.3 t"), ("or naphtha", "3.2 t")], out=[("carbon dioxide", "1 to 1.6 t")], heat="18.9 GJ in, 14.1 GJ out", w=6.3)
    words(c, 3.4, 2.55, ["The carbon dioxide is that", "of methane burned for the heat."])
    words(c, 9.95, 2.55, ["Most of the heat leaves again", "as steam and as fuel gas."])
    says(c, 6.45, 0.9, "computed from the equation")
    says(c, 13.1, 0.9, "measured in plants, 1997")

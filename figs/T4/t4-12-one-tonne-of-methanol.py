"""T4, Chapter 12, Section 6. The accounts of one tonne of methanol from natural gas and from carbon dioxide."""

from _t4_12 import BURN_METHANE, FULL, HYDROGEN, METHANOL, TONNE, figure, molar, page, tonne, words

H = 1.6
CH4, O2 = TONNE["methane"], molar("O2") / 2 / METHANOL
CURRENT = TONNE["h2"] * HYDROGEN
assert (round(O2, 2), round(CURRENT, 1), round(3.6 * CURRENT), round(CH4 * abs(BURN_METHANE) / molar("CH4"))) == (0.50, 9.4, 34, 25)


@figure("t4-12-one-tonne-of-methanol", size=(FULL, H), kind="drawing",
        alt="Two boxes, each for one tonne of methanol. From natural gas: 0.50 tonnes of methane with 25 gigajoules and 0.50 tonnes of oxygen go in. From carbon dioxide: 1.37 tonnes of carbon dioxide, 0.189 tonnes of hydrogen and for it 9.4 megawatt hours or 34 gigajoules of electricity go in, and 0.56 tonnes of water come out.")
def way(c):
    page(c, FULL, H)
    words(c, 3.3, 3.8, "from natural gas")
    tonne(c, 3.3, 3.4, "methanol", goes_in=((f"methane, {CH4 * abs(BURN_METHANE) / molar('CH4'):.0f} GJ", f"{CH4:.2f} t"), ("oxygen", f"{O2:.2f} t")),
          source="computed, at best", w=5.4)
    words(c, 9.75, 3.8, "from carbon dioxide")
    tonne(c, 9.75, 3.4, "methanol", goes_in=(("carbon dioxide", f"{TONNE['co2']:.2f} t"), ("hydrogen", f"{TONNE['h2']:.3f} t"), (f"electricity for it, {3.6 * CURRENT:.0f} GJ", f"{CURRENT:.1f} MWh")),
          out=(("water", f"{TONNE['water']:.2f} t"),), source="computed, at best", w=7.0)

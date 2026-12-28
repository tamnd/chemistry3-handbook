"""T4, Chapter 3, Section 5. The box of one tonne of hydrogen."""

from _t4_03 import BURN_METHANE, CO2_EQUATION, CO2_FIRE, FULL, H2, figure, molar, page, tonne, words

H = 2.35


@figure("t4-03-one-tonne-of-hydrogen", size=(FULL, H), kind="drawing",
        alt="The box of one tonne of hydrogen, computed. In: methane for the gas 1.99 tonnes, methane for the fire 0.41 tonnes, water 4.47 tonnes. Out: carbon dioxide from the equation 5.46 tonnes, carbon dioxide from the fire 1.12 tonnes. Heat: 120 gigajoules in all the methane, as much as the tonne of hydrogen gives when it burns.")
def way(c):
    page(c, FULL, H)
    ch4 = molar("CH4") / molar("CO2")
    gas, fire = CO2_EQUATION * ch4, CO2_FIRE * ch4
    energy = (gas + fire) * BURN_METHANE / molar("CH4")
    water = 2 * molar("H2O") / (4 * H2)
    assert (round(gas, 2), round(fire, 2), round(water, 2), round(energy), round(241.82 / H2)) == (1.99, 0.41, 4.47, 120, 120)
    tonne(c, 5.0, 5.75, "hydrogen", goes_in=[("methane, for the gas", f"{gas:.2f} t"), ("methane, for the fire", f"{fire:.2f} t"), ("water", f"{water:.2f} t"), ("energy of the methane", f"{energy:.0f} GJ")],
          out=[("CO₂ from the equation", f"{CO2_EQUATION:.2f} t"), ("CO₂ from the fire", f"{CO2_FIRE:.2f} t")], source="computed, no heat lost", w=7.4, row=0.5)
    words(c, 11.1, 3.5, ["Real plants:", "6.6 to 9.3 t", "of CO₂ in all"])

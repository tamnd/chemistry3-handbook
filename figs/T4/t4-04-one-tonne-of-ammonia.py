"""T4, Chapter 4, Section 6. The account of one tonne of ammonia after the equation of the whole plant."""

from _t4_04 import AMMONIA, FULL, figure, heat, molar, page, tonne, words

H = 2.5


@figure("t4-04-one-tonne-of-ammonia", size=(FULL, H), kind="drawing",
        alt="The box of one tonne of ammonia, computed from the equation. In: methane 0.41 tonnes with 20.6 gigajoules, water 0.66 tonnes, nitrogen of the air 0.82 tonnes, oxygen of the air 0.23 tonnes. Out: carbon dioxide 1.13 tonnes. Heat of the synthesis: 2.7 gigajoules.")
def way(c):
    page(c, FULL, H)
    t = 16 * molar("NH3")
    gas, water, n, o, co2 = 7 * molar("CH4") / t, 10 * molar("H2O") / t, 8 * molar("N2") / t, 2 * molar("O2") / t, 7 * molar("CO2") / t
    assert abs(gas + water + n + o - co2 - 1) < 1e-4
    assert [f"{v:.2f}" for v in (gas, water, n, o, co2)] == ["0.41", "0.66", "0.82", "0.23", "1.13"]
    tonne(c, 5.0, 6.15, "ammonia", goes_in=[("methane", f"{gas:.2f} t"), ("energy of this methane", f"{AMMONIA['methane']:.1f} GJ"), ("water", f"{water:.2f} t"), ("nitrogen of the air", f"{n:.2f} t"), ("oxygen of the air", f"{o:.2f} t")],
          out=[("carbon dioxide", f"{co2:.2f} t")], heat=f"{-heat(25) * 1000 / molar('NH3') / 1000:.1f} GJ from the synthesis", source="computed from the equation", w=8.2, row=0.54)
    words(c, 11.3, 4.4, ["A good plant:", "28 GJ and", "1.54 t of CO₂"])
    words(c, 11.3, 2.0, ["In the ammonia", "itself: 18.6 GJ"])

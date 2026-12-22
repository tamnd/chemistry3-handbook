"""P2, Chapter 3, fig:hea-fuels-per-gram. The heat of six fuels for each gram, with liquid water as the product."""

from _p2_03 import HEAT_OUT, dh, hf, molar

from chb.figlib import WIDE, figure, tint

# octane C8H18 stands for petrol: the enthalpy of formation of the liquid, -250.0 kJ/mol, from Prosen and Rossini 1945 in the
# NIST Chemistry WebBook. Spruce with no bark, dried: gross heat in a closed calorimeter, 18.7 kJ/g, Xu and others 2022, Table 1.
OCTANE = -(8 * hf("CO2(g)") + 9 * hf("H2O(l)") + 250.0) / molar(C=8, H=18)
SPRUCE = 18.7
FUELS = [
    ("hydrogen", -dh({"H2(g)": 1}, {"H2O(l)": 1}) / molar(H=2)),
    ("methane", -dh({"CH4(g)": 1}, {"CO2(g)": 1, "H2O(l)": 2}) / molar(C=1, H=4)),
    ("octane, as in petrol", OCTANE),
    ("graphite, as in charcoal", -hf("CO2(g)") / molar(C=1)),
    ("ethanol", -dh({"C2H5OH(l)": 1}, {"CO2(g)": 2, "H2O(l)": 3}) / molar(C=2, H=6, O=1)),
    ("spruce wood, dry", SPRUCE)]
assert [round(v, 1) for _, v in FUELS] == [141.8, 55.5, 47.9, 32.8, 29.7, 18.7]


@figure("p2-03-fuels-per-gram", size=(WIDE, 2.2), aspect="auto", kind="graph",
        alt="Six horizontal bars of heat in kilojoules for each gram of fuel: hydrogen 141.8, methane 55.5, octane 47.9, graphite "
            "32.8, ethanol 29.7 and dry spruce wood 18.7.")
def fuels_per_gram(c):
    c.view(-72, 160, -8.6, 0.4)
    for i, (name, v) in enumerate(FUELS):
        y = -1.1 * i
        c.polygon([(0, y - 0.8), (v, y - 0.8), (v, y), (0, y)], fill=tint(HEAT_OUT, 0.6), color=HEAT_OUT, width=0.7)
        c.text((-3, y - 0.4), name, pos="left", gap=0)
        c.label((v + 2, y - 0.4), f"{v:.1f}", pos="right", gap=0)
    base = -6.7
    c.segment((0, 0.3), (0, base), width=0.8)
    c.segment((0, base), (150, base), width=0.7)
    for x in range(0, 151, 50):
        c.segment((x, base), (x, base - 0.18), width=0.6)
        c.label((x, base - 0.18), str(x), pos="below", size="footnotesize", tick=True)
    c.text((75, base - 1.5), "heat (kJ for each gram of fuel)", pos="center")

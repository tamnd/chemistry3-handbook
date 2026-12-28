"""T4, Chapter 3, Section 5. Two streams of carbon dioxide for one tonne of hydrogen, as bands."""

from _t4_03 import CO2_EQUATION, CO2_FIRE, ENERGY, FULL, GONE, MASS, figure, page, says, tint, words

H = 2.5
PER = 0.36                                                  # centimetres for one tonne of carbon dioxide


@figure("t4-03-carbon-of-one-tonne", size=(FULL, H), kind="drawing",
        alt="A band of methane, 2.40 tonnes, splits into two. The wide band of 1.99 tonnes goes into the gas and gives 5.46 tonnes of carbon dioxide from the equation, which leaves nearly pure. The narrow band of 0.41 tonnes is burned and gives 1.12 tonnes of carbon dioxide in the smoke, mixed with nitrogen.")
def way(c):
    page(c, FULL, H)
    a, b = PER * CO2_EQUATION, PER * CO2_FIRE
    top = 5.0
    mid = top - a
    c.path([(2.5, top), (4.3, top), (4.3, mid), (2.5, mid)], closed=True, color=MASS, width=0.6, fill=tint(MASS, 0.5))
    c.path([(2.5, mid), (4.3, mid), (4.3, mid - b), (2.5, mid - b)], closed=True, color=MASS, width=0.6, fill=tint(MASS, 0.65))
    words(c, 2.35, (top + mid - b) / 2, ["methane", f"{(CO2_EQUATION + CO2_FIRE) * 16.043 / 44.009:.2f} t"], pos="left", colour=MASS)
    c.path([(4.3, top), (8.3, top), (8.3, mid), (4.3, mid)], closed=True, color=GONE, width=0.6, fill=tint(GONE, 0.5))
    words(c, 6.3, (top + mid) / 2, ["into the gas:", f"{CO2_EQUATION * 16.043 / 44.009:.2f} t of methane"])
    low = 1.75
    c.path([(4.3, mid), (5.0, mid), (6.0, low), (8.3, low), (8.3, low - b), (5.7, low - b), (4.7, mid - b), (4.3, mid - b)], closed=True, color=ENERGY, width=0.6, fill=tint(ENERGY, 0.6))
    words(c, 4.6, 1.3, ["into the fire:", f"{CO2_FIRE * 16.043 / 44.009:.2f} t of methane"], pos="left", colour=ENERGY)
    words(c, 8.5, (top + mid) / 2, [f"{CO2_EQUATION:.2f} t of carbon dioxide", "from the equation,", "nearly pure"], pos="right", colour=GONE)
    words(c, 8.5, low - b / 2, [f"{CO2_FIRE:.2f} t of carbon dioxide", "in smoke, with much nitrogen"], pos="right", colour=ENERGY)
    words(c, 6.7, 5.75, "for one tonne of hydrogen")
    says(c, 13.3, 0.3, "computed: no heat is lost")

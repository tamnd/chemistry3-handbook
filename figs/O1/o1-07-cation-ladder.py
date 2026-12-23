"""O1, Chapter 7, fig:hil-cation-ladder. The cost of six cations in the gas, from the bond energy and the ionization energy."""

from _o1_07 import HIGH, HILL, page

from chb.figlib import FULL, figure

EV = 96.485
ROWS = (("methyl", r"\mathrm{CH_3^+}", 439, 9.84, 0), ("primary", r"\mathrm{CH_3CH_2^+}", 423, 8.117, 0),
        ("secondary", r"\mathrm{(CH_3)_2CH^+}", 413, 7.37, 0), ("tertiary", r"\mathrm{(CH_3)_3C^+}", 404, 6.70, 0),
        ("allyl", r"\mathrm{CH_2{=}CH{-}CH_2^+}", 372, 8.13, 1), ("benzyl", r"\mathrm{C_6H_5{-}CH_2^+}", 376, 7.242, 1))
COST = {name: round(d + EV * e) for name, _, d, e, _ in ROWS}
assert COST == {"methyl": 1388, "primary": 1206, "secondary": 1124, "tertiary": 1050, "allyl": 1156, "benzyl": 1075}


@figure("o1-07-cation-ladder", size=(FULL, 3.4), kind="energy-profile",
        alt="Six levels on an axis from 1000 to 1400 kilojoule per mole. Left: methyl 1388, primary 1206, secondary 1124, tertiary 1050. Right: allyl 1156 and benzyl 1075.")
def ladder(c):
    page(c, FULL, 3.4)

    def y(e):
        return 0.55 + 0.0181 * (e - 1000)

    for e in range(1000, 1401, 100):
        c.segment((1.2, y(e)), (13.3, y(e)), color="light", width=0.4)
        c.label((1.2, y(e)), str(e), pos="left", gap=3, size="footnotesize", tick=True)
    c.segment((1.2, y(1000)), (1.2, y(1400)), color="ink", width=0.6)
    c.text((0.1, 8.35), "cost (kJ/mol)", pos="right", gap=0)
    for name, formula, _, _, col in ROWS:
        x, h, ink = 1.6 + 6.0 * col, y(COST[name]), (HILL, HIGH)[col]
        c.segment((x, h), (x + 1.6, h), color=ink, width=2.2)
        c.text((x + 1.7, h + 0.02), f"{COST[name]}", pos="right", gap=2, color=ink)
        c.text((x + 0.8, h), name, pos="above", gap=3, color=ink)
        c.label((x + 2.55, h), formula, pos="right", gap=2)
    c.text((7.6, 7.35), "one neighbour with a", pos="right", gap=0, color=HIGH)
    c.text((7.6, 6.93), "π system", pos="right", gap=0, color=HIGH)
    c.text((1.6, 0.2), "0, 1, 2, 3 methyl groups", pos="right", gap=0, color=HILL)

"""P3, Chapter 13, fig:sqz-three-values-of-one-heat. The heat of formation of ammonia: tables, calorimeters, tubes, our fit."""

from _p3_13 import GOLD, HF, LEAF, ROSE, SKY, best, dot, page, rect, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
FIT = round(HF + best(), 2)
assert FIT == -45.55 and round(HF, 2) == -45.90
CAL = 4.184
# NIST-JANAF tables, Monograph 9, page 1343, in kcal/mol. Tubes: third law, Larson and Dodge; Haber and others at 30 atm;
# Haber and Maschke; Schulz and Schaefer. Calorimeters: Becker and Roth; Haber and others; Haber and Tamaru; Wittig and Schmatz.
TUBES = [v * CAL for v in (-10.88, -10.86, -10.85, -10.87)]
FLAMES = [v * CAL for v in (-11.00, -11.10, -10.97, -10.99)]
assert [round(v, 2) for v in TUBES] == [-45.52, -45.44, -45.40, -45.48]
assert [round(v, 2) for v in FLAMES] == [-46.02, -46.44, -45.90, -45.98]


@figure("p3-13-three-values-of-one-heat", size=(FULL, 2.9), kind="graph",
        alt="A line of the heat of formation in kilojoules per mole from minus 46.5 to minus 45.3 with five rows. CODATA: minus "
            "45.94 with a bar of 0.35. JANAF tables: minus 45.90 with a bar of 0.4. Four calorimeters: from minus 46.44 to "
            "minus 45.90. Four tubes with ammonia at balance: from minus 45.52 to minus 45.40. Our fit to the yields of 1923: "
            "minus 45.55, beside the tubes.")
def three_values_of_one_heat(c):
    page(c, FULL, 2.9)

    def at(v):
        return 4.4 + 7.0 * (v + 46.5)

    c.segment((at(-46.45), 1.35), (at(-45.35), 1.35), width=1.0)
    for k in range(6):
        v = -46.4 + 0.2 * k
        c.segment((at(v), 1.25), (at(v), 1.45), width=0.9)
        words(c, (at(v), 1.25), f"−{-v:.1f}", pos="below", gap=2)
    words(c, (4.2, 0.95), "kJ/mol", pos="left", color="mutedtext", gap=2)
    for y, name, v, bar, colour in ((6.2, "CODATA", -45.94, 0.35, SKY), (5.2, "JANAF tables", HF, 0.4, SKY)):
        words(c, (4.0, y), name, pos="left", color=colour, gap=2)
        rect(c, at(v - bar), y - 0.12, at(v + bar), y + 0.12, tint(colour, 0.7), colour=colour, width=0.5)
        dot(c, (at(v), y), colour, r=0.12)
        words(c, (at(v), y), f"−{-v:.2f} ± {bar:g}", pos="above", color=colour, gap=5)
    for y, name, row, colour in ((4.0, "four calorimeters", FLAMES, GOLD), (3.0, "four tubes", TUBES, LEAF)):
        words(c, (4.0, y), name, pos="left", color=colour, gap=2)
        c.segment((at(-46.45), y), (at(-45.35), y), color="light", width=0.6)
        for v in row:
            dot(c, (at(v), y), colour, r=0.12)
    words(c, (4.0, 2.05), "our fit, 1923", pos="left", color=ROSE, gap=2)
    dot(c, (at(FIT), 2.05), ROSE, r=0.12)
    words(c, (at(FIT), 2.05), f"−{-FIT:.2f}", pos="left", color=ROSE, gap=6)

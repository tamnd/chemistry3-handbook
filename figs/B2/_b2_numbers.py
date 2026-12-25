"""The shared numbers of B2: Tables A to G of Section 3.2 of docs/plan/volumes/B2.md, with their sources there, and what
follows from them. A figure takes its number from here, so that a corrected value changes on every page. Correct a number here
and in the plan in the same pull request, and say from which source.

Run the file by itself: it computes each table again and compares it with the plan.
"""

import math

R, F = 8.314462618e-3, 96.48533212               # kJ/(mol K) and kJ/(V mol)
ROOM, BODY = 298.15, 310.15                       # K
ATP0 = -30.5                                      # ATP + H2O -> ADP + phosphate at pH 7, kJ/mol

# Table B: ATP, ADP and phosphate in mmol/L. The third cell is invented
CELLS = {"E. coli in glucose": (9.6, 0.56, 20.0), "red blood cell": (1.85, 0.14, 1.0), "invented, tired": (5.0, 5.0, 5.0)}

# Table C: the red blood cell, concentrations in mmol/L, and NAD+ : NADH
RED = {"glucose": 5.0, "G6P": 0.083, "F6P": 0.014, "FBP": 0.031, "DHAP": 0.14, "GAP": 0.019, "BPG": 0.001, "3PG": 0.12, "2PG": 0.03, "PEP": 0.023,
       "pyruvate": 0.051, "ATP": 1.85, "ADP": 0.14, "Pi": 1.0}
NAD_RATIO = 1000.0
# the ten steps: what goes in, what comes out, the standard value at pH 7, and how often the step runs for one glucose
STEPS = [(("glucose", "ATP"), ("G6P", "ADP"), -16.7, 1), (("G6P",), ("F6P",), 1.67, 1), (("F6P", "ATP"), ("FBP", "ADP"), -14.2, 1),
         (("FBP",), ("DHAP", "GAP"), 23.9, 1), (("DHAP",), ("GAP",), 7.56, 1), (("GAP", "Pi"), ("BPG",), 6.30, 2),
         (("BPG", "ADP"), ("3PG", "ATP"), -18.9, 2), (("3PG",), ("2PG",), 4.4, 2), (("2PG",), ("PEP",), 1.8, 2), (("PEP", "ADP"), ("pyruvate", "ATP"), -31.7, 2)]

# Table D: standard redox potentials at pH 7 in V, and the electrons of the pair. Ubiquinone: sarewicz2021 (others have 0.10); cytochrome c: wikipediacytochromec2026;
# the rest but P680: wikipediahalfreactions2026. The rows are in data/B2/half-reactions
LADDER = {"acetate / acetaldehyde": (-0.58, 2), "H+ / H2": (-0.41, 2), "NADP+ / NADPH": (-0.320, 2), "NAD+ / NADH": (-0.320, 2), "FAD / FADH2": (-0.22, 2),
          "pyruvate / lactate": (-0.19, 2), "oxaloacetate / malate": (-0.17, 2), "fumarate / succinate": (0.03, 2), "ubiquinone / QH2": (0.07, 2),
          "cytochrome c": (0.25, 1), "O2 / H2O2": (0.30, 2), "O2 / H2O": (0.82, 4), "P680+ / P680": (1.3, 1)}

# Table E: one glucose. Carriers in the order NADH outside, NADH inside, QH2; ATP or GTP made at once
GLUCOSE_H, GLUCOSE_G = -2803.0, -2878.0
CARRIERS, AT_ONCE = (2, 8, 2), 4

# Table F: protons that cross for two electrons, and those that a phosphate costs at the carrier
FROM_NADH, FROM_QH2, CARRIER, TEETH = 10, 6, 1, 8

# Table G: kJ/mol, g/mol, and the moles of O2 and CO2 for one mole
FUELS = {"glucose": (2803.0, 180.16, 6, 6), "palmitic acid": (9978.0, 256.42, 23, 16)}
LABEL = {"fat": 37.0, "carbohydrate": 17.0, "protein": 17.0}      # kJ/g on a food label
DAY, OXYGEN_HEAT = 10000.0, 460.0                                 # the example day in kJ, and the heat for one mole of O2 in kJ


def tenfold(kelvin=ROOM):
    """Table A: kJ/mol for a factor of ten in a quotient."""
    return R * kelvin * math.log(10)


def real(standard, up, down, kelvin=BODY):
    """The Gibbs energy of a reaction in kJ/mol from its standard value and from the concentrations in mmol/L of what comes
    out (up) and of what goes in (down)."""
    q = math.prod(x / 1000 for x in up) / math.prod(x / 1000 for x in down)
    return standard + R * kelvin * math.log(q)


def atp(cell="red blood cell"):
    """Table B: ATP + H2O -> ADP + phosphate in a cell, kJ/mol."""
    t, d, p = CELLS[cell]
    return real(ATP0, (d, p), (t,))


def step(n):
    """Table C: the Gibbs energy of step n of glycolysis (1 to 10) in the red blood cell, kJ/mol, for one run of the step."""
    down, up, standard, _ = STEPS[n - 1]
    g = real(standard, [RED[x] for x in up], [RED[x] for x in down])
    return g - R * BODY * math.log(NAD_RATIO) if n == 6 else g


def fall(giver, taker, electrons=2):
    """Table D: kJ/mol for electrons that go from one pair to another. A negative number runs by itself."""
    return -electrons * F * (LADDER[taker][0] - LADDER[giver][0])


def per_atp(teeth=TEETH, carrier=CARRIER):
    """Table F: protons for one ATP."""
    return teeth / 3 + carrier


def yield_of_glucose(good_shuttle=True, teeth=TEETH, small_costs=False, leak=0.0):
    """Table F and the milestone: ATP for one glucose. The better shuttle brings the two NADH of the outside in as NADH, the
    other one hands their electrons to QH2. small_costs counts one proton for each GTP and one for each NADH of the better shuttle."""
    outside, inside, q = CARRIERS
    h = inside * FROM_NADH + q * FROM_QH2 + outside * (FROM_NADH if good_shuttle else FROM_QH2)
    if small_costs:
        h -= 2 + (outside if good_shuttle else 0)
    return h * (1 - leak) / per_atp(teeth) + AT_ONCE


def per_gram(fuel):
    """Table G: kJ/g."""
    heat, mass, *_ = FUELS[fuel]
    return heat / mass


def check():
    """Each table of the plan again. A wrong number stops here."""
    assert (round(R * ROOM, 3), round(R * BODY, 3), round(tenfold(), 2), round(tenfold(BODY), 2)) == (2.479, 2.579, 5.71, 5.94)
    assert (round(1000 * tenfold() / F, 1), round(1000 * tenfold(BODY) / F, 1)) == (59.2, 61.5)
    assert [round(atp(c)) for c in CELLS] == [-48, -55, -44]
    got = [step(n) for n in range(1, 11)]
    for n, (g, plan) in enumerate(zip(got, (-33.9, -2.9, -18.8, -0.25, 2.4, -1.3, 0.1, 0.8, 1.1, -23.0), strict=True), 1):
        assert abs(g - plan) < 0.06, (n, g)
    assert round(sum(s[2] * s[3] for s in STEPS), 1) == -74.0 and round(sum(g * s[3] for g, s in zip(got, STEPS, strict=True))) == -98
    nad, q, c, o = "NAD+ / NADH", "ubiquinone / QH2", "cytochrome c", "O2 / H2O"
    assert [round(fall(*p)) for p in ((nad, o), ("fumarate / succinate", o), (nad, "pyruvate / lactate"), (nad, q), (q, c), (c, o))] == [-220, -152, -25, -75, -35, -110]
    for shift, ratio in ((0.040, 20), (0.050, 42)):
        assert round(math.exp(2 * F * shift / (R * BODY))) == ratio
    assert [round(per_atp(t), 2) for t in (8, 10)] == [3.67, 4.33] and round(per_atp(14, 0), 2) == 4.67
    assert [round(p / per_atp(t), 2) for t in (8, 10) for p in (FROM_NADH, FROM_QH2)] == [2.73, 1.64, 2.31, 1.38]
    assert [round(yield_of_glucose(g, small_costs=s), 1) for s in (False, True) for g in (True, False)] == [34.5, 32.4, 33.5, 31.8]
    assert [round(yield_of_glucose(small_costs=True, leak=k), 1) for k in (0.1, 0.2, 0.3)] == [30.5, 27.6, 24.6]
    assert [round(per_gram(f), 1) for f in FUELS] == [15.6, 38.9] and [round(v[0] / v[2]) for v in FUELS.values()] == [467, 434]
    assert (round(1e6 * DAY / 1000 / 86400), round(DAY / OXYGEN_HEAT, 1)) == (116, 21.7)
    return "the tables of the plan agree"


if __name__ == "__main__":
    print(check())

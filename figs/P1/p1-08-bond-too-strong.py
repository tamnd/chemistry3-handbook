"""P1, Chapter 8, fig:pul-bond-too-strong. Four bond energies against the mean of the two pure bonds."""

from _p1_08 import CLOUD, PUSH

from chb.figlib import FULL, figure, tint

# kJ/mol: enthalpies of formation at 298.15 K, CODATA Key Values (cox1989): atoms, molecules X2 in the gas, molecules HX
ATOM = {"H": 217.998, "F": 79.38, "Cl": 121.301, "Br": 111.87, "I": 106.76}
GAS = {"H": 0.0, "F": 0.0, "Cl": 0.0, "Br": 30.91, "I": 62.42}
HX = {"F": -273.30, "Cl": -92.31, "Br": -36.29, "I": 26.50}
PURE = {s: 2 * ATOM[s] - GAS[s] for s in ATOM}
BOND = {s: ATOM["H"] + ATOM[s] - e for s, e in HX.items()}
MEAN = {s: (PURE["H"] + PURE[s]) / 2 for s in HX}
assert {s: round(BOND[s] - MEAN[s]) for s in HX} == {"F": 273, "Cl": 92, "Br": 52, "I": 5}
assert [round(e, 1) for e in (PURE["H"], PURE["F"], BOND["F"], MEAN["F"])] == [436.0, 158.8, 570.7, 297.4]


@figure("p1-08-bond-too-strong", size=(FULL, 2.8), kind="graph",
        alt="Four columns for the bonds HF, HCl, HBr and HI. The pale part of each is the mean of the two pure bonds, from 297 "
            "to 339 kilojoules per mole. The brown part on top is what the measured bond has more: 273 in HF, 92 in HCl, 52 "
            "in HBr and only 5 in HI.")
def too_strong(c):
    k = 0.0075
    for i, s in enumerate(HX):
        x = 1.6 + 2.5 * i
        m, b = k * MEAN[s], k * BOND[s]
        c.polygon([(x - 0.6, 0), (x + 0.6, 0), (x + 0.6, m), (x - 0.6, m)], fill=tint(CLOUD, 0.6), color="muted", width=0.7)
        c.polygon([(x - 0.6, m), (x + 0.6, m), (x + 0.6, b), (x - 0.6, b)], fill=tint(PUSH, 0.35), color=PUSH, width=0.8)
        c.label((x, m / 2), f"{MEAN[s]:.0f}", pos="center")
        c.label((x + 0.65, (m + b) / 2), f"+{BOND[s] - MEAN[s]:.0f}", pos="right", color=PUSH)
        c.label((x, 0), rf"\mathrm{{H{s}}}", pos="below", gap=4)
    c.segment((0.5, 0), (11.4, 0), width=0.8)
    c.text((3.3, 4.1), "surplus of the measured bond", pos="right", color=PUSH)
    c.text((3.3, 3.55), "mean of the two pure bonds, in kJ/mol", pos="right", color="muted")

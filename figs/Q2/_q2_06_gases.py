"""The gases of Q2 Chapter 6 from measured numbers: mass, constants of turning in 1/cm, equal turns, bands in 1/cm and the entropy of the tables.

`python figs/Q2/_q2_06_gases.py` prints the numbers that stand in the text. Entropies in J/(mol K), energies in kJ/mol, all at 1 bar. Bands,
constants and the entropies of methane and ethane: refs/cccbdb2022, refs/cccbdbfundamentals2022, refs/huberherzberg2026. The other entropies
and the heats of formation: refs/cox1989. No number of a run of ours is in this file.
"""

import csv
import os

import _q2_06_numbers as num

GASES = {
    "water": (18.015, (27.877, 14.512, 9.285), 2, (3657, 1595, 3756), 188.835),
    "methane": (16.043, (5.2412,) * 3, 12, (2917, 1534, 1534, 3019, 3019, 3019, 1306, 1306, 1306), 186.37),
    "nitrogen": (28.014, (1.989582,), 2, (2330,), 191.609),
    "carbon monoxide": (28.010, (1.922529,), 1, (2143,), 197.660),
    "carbon dioxide": (44.009, (0.39021,), 2, (1333, 2349, 667, 667), 213.785),
    "ethane": (30.070, (2.51967, 0.68341, 0.68341), 6, (2954, 1388, 995, 289, 2896, 1379, 2969, 2969, 1468, 1468, 1190, 1190, 2985, 2985, 1469, 1469, 822, 822), 229.16),
    "hydrogen": (2.016, (59.322,), 2, (4161,), 130.680),
}
SIX = ("water", "methane", "nitrogen", "carbon monoxide", "carbon dioxide", "ethane")
SHIFT = {"carbon monoxide": -1, "water": -1, "carbon dioxide": 1, "hydrogen": 1}
FORMED = {"carbon monoxide": -110.53, "water": -241.826, "carbon dioxide": -393.51, "hydrogen": 0.0, "nitrogen": 0.0, "ammonia": -45.94}
WELL = 6.92                                              # the entropy of the twist of ethane from the levels in its curve


def climb(name, t=num.ROOM):
    """The steps of the staircase over the bottom of the valley, with each vibration as a spring that has the measured band."""
    mass, turns, same, waves, book = GASES[name]
    s = {"zero": sum(num.zero(w) for w in waves), "push": num.R * t / 1000,
         "heat": (1.5 + (1.0 if len(turns) == 1 else 1.5)) * num.R * t / 1000 + sum(num.warm(w, t) for w in waves),
         "fly": num.flight(mass, t), "turn": num.turn(turns, same, t), "shake": sum(num.shake(w, t) for w in waves), "book": book}
    s["S"] = s["fly"] + s["turn"] + s["shake"]
    s["warm"] = s["heat"] + s["push"]
    return s


def formation():
    """The heat of the shift at 298.15 K from the tables."""
    return sum(k * FORMED[s] for s, k in SHIFT.items())


def gibbs(t):
    """The Gibbs energy of the shift at t: one heat from calorimeters, all the rest from our sums."""
    at_room, here = ({s: climb(s, x) for s in SHIFT} for x in (num.ROOM, t))
    heat = formation() + sum(k * (here[s]["warm"] - at_room[s]["warm"]) for s, k in SHIFT.items())
    return heat - t / 1000 * sum(k * here[s]["S"] for s, k in SHIFT.items())


def book():
    """The Gibbs energy of the shift by temperature from the tables of 1998 (refs/janaf1998)."""
    path, out = os.path.join(num.HERE, "..", "..", "data", "P3", "water-gas", "extract", "gibbs.csv"), {}
    with open(path, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            sign = {"CO": -1, "H2O": -1, "CO2": 1}.get(r["substance"], 0)
            out[float(r["T_K"])] = out.get(float(r["T_K"]), 0.0) + sign * float(r["dfG_kJ_per_mol"])
    return out


def constant(energy, t):
    return num.math.exp(-1000 * energy / (num.R * t))


assert f"{num.in_a_well(1024, 10.725):.2f}" == f"{WELL:.2f}"

if __name__ == "__main__":
    for name in GASES:
        s = climb(name)
        print(f"{name:16s}", {k: round(v, 2) for k, v in s.items()}, f"misfit {s['S'] - s['book']:+.2f}")
    for t, v in book().items():
        print(t, f"tables {v:.3f} {constant(v, t):.4g} | ours {gibbs(t):.3f} {constant(gibbs(t), t):.4g} | {gibbs(t) - v:+.3f}")

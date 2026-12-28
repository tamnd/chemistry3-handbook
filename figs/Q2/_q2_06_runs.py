"""The runs of Q2 Chapter 6: the tables of data/Q2/soft-waves and data/Q2/waves-small, and the staircase from E to G made from them.

`python figs/Q2/_q2_06_runs.py` prints the numbers that stand in the text. Entropies in J/(mol K), energies in kJ/mol, all at 1 bar.
"""

import csv
import os

import _q2_06_numbers as num

# structure: things in the formula, equal turns, measured entropy at 298.15 K (cccbdb2022; the values of N2, CO, CO2, water and ammonia are those of cox1989)
GASES = {
    "nitrogen": ("N N", 2, 191.61), "carbon-monoxide": ("C O", 1, 197.66), "carbon-dioxide": ("C O O", 2, 213.79), "hydrogen": ("H H", 2, 130.68),
    "water": ("O H H", 2, 188.84), "ammonia": ("N H H H", 3, 192.77), "ammonia-flat": ("N H H H", 6, None), "ethane": ("C " * 2 + "H " * 6, 6, 229.16),
    "butane-anti": ("C " * 4 + "H " * 10, 2, 310.02), "butane-gauche": ("C " * 4 + "H " * 10, 2, 310.02), "acetone": ("C " * 3 + "O " + "H " * 6, 2, 295.46),
    "water-tzvp": ("O H H", 2, 188.84), "water-pair-tzvp": ("O O H H H H", 1, None), "formaldehyde": ("C O H H", 2, None),
}
SIX = ("water", "ammonia", "nitrogen", "carbon-monoxide", "carbon-dioxide", "butane-anti")
RULES = {"spring": num.shake, "raised": num.raised, "mixed": num.mixed}
SHIFT = {"carbon-monoxide": -1, "water": -1, "carbon-dioxide": 1, "hydrogen": 1}


def pick(folder, name, **key):
    return [r for r in num.table(folder, name) if all(r[k] == v for k, v in key.items())]


def gas(structure, method=None, basis="def2-tzvp", stop="middle", grid="fine"):
    """One structure of a run: soft-waves without a method, waves-small with one."""
    if method:
        folder, key = "waves-small", {"method": method, "set": basis, "structure": structure}
    else:
        folder, key = "soft-waves", {"structure": structure, "stop": stop, "grid": grid}
    (e,), waves = pick(folder, "energies", **key), pick(folder, "waves", **key)
    turns = [float(e[k]) for k in ("A_per_cm", "B_per_cm", "C_per_cm") if e[k]]
    things, same, book = GASES[structure]
    return {"E": num.KJ * float(e["energy_Eh"]), "turns": turns if len(turns) == 3 else turns[-1:], "waves": [float(w["wave_per_cm"]) for w in waves],
            "mass": sum(num.MASS[s] for s in things.split()), "same": same, "book": book, "functions": int(e["functions"])}


def climb(g, t=num.ROOM, rule="spring"):
    """The steps of the staircase for one gas."""
    real = [w for w in g["waves"] if w > 0]
    s = {"E": g["E"], "zero": sum(num.zero(w) for w in real), "push": num.R * t / 1000,
         "heat": (1.5 + (1.0 if len(g["turns"]) == 1 else 1.5)) * num.R * t / 1000 + sum(num.warm(w, t) for w in real),
         "fly": num.flight(g["mass"], t), "turn": num.turn(g["turns"], g["same"], t), "shake": sum(RULES[rule](w, t) for w in real)}
    s["S"] = s["fly"] + s["turn"] + s["shake"]
    s["H"] = s["E"] + s["zero"] + s["heat"] + s["push"]
    s["G"] = s["H"] - t * s["S"] / 1000
    return s


def change(parts, t=num.ROOM, energy=None):
    """The steps of a reaction. parts is a list of (number, gas); energy replaces the step in E."""
    out = {}
    for n, g in parts:
        for k, v in climb(g, t).items():
            out[k] = out.get(k, 0.0) + n * v
    if energy is not None:
        for k in ("H", "G"):
            out[k] += energy - out["E"]
        out["E"] = energy
    return out


def shift(method="B3LYP", basis="def2-tzvp"):
    return [(n, gas(s, method, basis)) for s, n in SHIFT.items()]


def pair():
    return [(-2, gas("water-tzvp")), (1, gas("water-pair-tzvp"))]


def book():
    """The Gibbs energy of the shift in kJ/mol, by temperature, from the tables of 1998 (janaf1998)."""
    path, out = os.path.join(num.HERE, "..", "..", "data", "P3", "water-gas", "extract", "gibbs.csv"), {}
    with open(path, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            sign = {"CO": -1, "H2O": -1, "CO2": 1}.get(r["substance"], 0)
            out[float(r["T_K"])] = out.get(float(r["T_K"]), 0.0) + sign * float(r["dfG_kJ_per_mol"])
    return out


def constant(gibbs, t):
    return num.math.exp(-1000 * gibbs / (num.R * t))


def misfit(t, parts, energy=None):
    """Computed Gibbs energy of the shift minus the one of the tables."""
    return change(parts, t, energy)["G"] - book()[t]


def flat_and_tilt(parts, low=298, high=1500):
    """The straight line under the misfit: its value at 0 K and its slope in J/(mol K)."""
    pts = [(t, misfit(t, parts)) for t in book() if low <= t <= high]
    slope, start = num.np.polyfit(*zip(*pts, strict=True), 1)
    return float(start), 1000 * float(slope), pts


def butane():
    """The entropy of butane from one shape, and from the straight shape with two bent ones in their shares."""
    out = {}
    for rule in RULES:
        a, g = (climb(gas(s), rule=rule) for s in ("butane-anti", "butane-gauche"))
        q = [1.0, *(2 * [num.math.exp(-1000 * (g["G"] - a["G"]) / (num.R * num.ROOM))])]
        p = [x / sum(q) for x in q]
        out[rule] = (a["S"], g["S"], p[1] + p[2], sum(x * (s["S"] - num.R * num.math.log(x)) for x, s in zip(p, (a, g, g), strict=True)))
    return out


def show():
    print("== six gases, B3LYP-D4/def2-SVP, spring | mixed | table | misfit spring, mixed")
    for s in (*SIX, "ethane", "butane-gauche"):
        g = gas(s)
        a, b, r = climb(g), climb(g, rule="mixed"), climb(g, rule="raised")
        print(f"{s:16s} fly {a['fly']:.2f} turn {a['turn']:.2f} shake {a['shake']:.2f} S {a['S']:.2f} mixed {b['S']:.2f} raised {r['S']:.2f} book {g['book']} | {a['S'] - g['book']:+.2f} {b['S'] - g['book']:+.2f} | low {g['waves'][:5]}")
    print("== butane (one shape, bent shape, share of the two bent ones, mixture)", {k: [round(x, 3) for x in v] for k, v in butane().items()})
    print("== acetone")
    for grid in ("coarse", "fine"):
        for stop in ("loose", "usual", "tight"):
            g = gas("acetone", stop=stop, grid=grid)
            print(grid, stop, g["waves"][:4], *(f"{k} S {climb(g, rule=k)['S']:.2f} TS {num.ROOM * climb(g, rule=k)['S'] / 1000:.2f}" for k in RULES))
    print("== one water, the pair, the shift")
    for name, parts in (("water", [(1, gas("water-tzvp"))]), ("pair", pair()), ("shift", shift())):
        print(name, {k: round(v, 2) for k, v in change(parts).items()})
    print("== shift by method, set: E, H, G at 298.15 K, K, misfit at 0 K, slope")
    for basis in ("6-31g*", "def2-tzvp"):
        for m in ("HF", "PBE", "B3LYP"):
            c, (a, b, _) = change(shift(m, basis)), flat_and_tilt(shift(m, basis))
            print(m, basis, *(f"{c[k]:.2f}" for k in "EHG"), f"{constant(c['G'], num.ROOM):.3g}", f"{a:.2f} {b:.2f}")
    print("== constant, B3LYP/def2-TZVP")
    for t, g in book().items():
        print(t, f"{constant(g, t):.4g}", f"{constant(change(shift(), t)['G'], t):.4g}", f"{misfit(t, shift()):.2f}")
    print("== waves of water and ammonia by method")
    for m in ("HF", "PBE", "B3LYP"):
        for s in ("water", "ammonia", "ammonia-flat"):
            g = gas(s, m)
            print(m, s, g["waves"], f"zero {climb(g)['zero']:.2f} E {g['E']:.2f}")
    base = float(pick("soft-waves", "turn", angle_deg="60")[0]["energy_Eh"])
    print("== turn of ethane", {r["angle_deg"]: round(num.KJ * (float(r["energy_Eh"]) - base), 2) for r in num.table("soft-waves", "turn")})


if __name__ == "__main__":
    show()

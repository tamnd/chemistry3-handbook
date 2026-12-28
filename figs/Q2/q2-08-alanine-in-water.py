"""Q2, Chapter 8, fig:sur-alanine. Alanine without charges and with two charges in a smooth water, from data/Q2/alanine-in-water."""
import math

from _q2_08 import FULL, HYBRID, INK, cluster, computed, figure, lines, num, page, rows

KJ = 2625.4996
VIEWS = {"neutral": (0, 0), "two charges": (0, 0)}


def held(atoms):
    """The hydrogen bonds inside the molecule: from a hydrogen atom on N or O to an O or N up to 260 pm away that is no neighbour of its own group."""
    near = {i: {j for j, (t, q) in enumerate(atoms) if j != i and math.dist(p, q) < (125 if "H" in (s, t) else 170)} for i, (s, p) in enumerate(atoms)}
    for i, (s, p) in enumerate(atoms):
        own = next(iter(near[i])) if s == "H" else None
        if own is not None and atoms[own][0] in "NO":
            for j, (t, q) in enumerate(atoms):
                if t in ("N", "O") and j != own and not near[j] & near[own] and math.dist(p, q) < 260:
                    yield i, j


@figure("q2-08-alanine-in-water", size=(FULL, 3.0), kind="molecule-3d", alt="TODO")
def chart(c):
    page(c, FULL, 3.0)
    e = {(r["form"], r["shape_from"], r["run"]): float(r["energy_Eh"]) for r in rows("Q2", "alanine-in-water", "extract", "energies.csv")}
    warm = {r["form"]: float(r["warm_1_bar_Eh"]) for r in rows("Q2", "alanine-in-water", "extract", "warm.csv")}
    zero = e["neutral", "gas", "gas"]
    for k, v in e.items():
        print(k, "%.1f" % (KJ * (v - zero)))
    print("in water %.1f, with warm parts %.1f" % (KJ * (e["two charges", "water", "water"] - e["neutral", "water", "water"]), KJ * (e["two charges", "water", "water"] - e["neutral", "water", "water"] + warm["two charges"] - warm["neutral"])))
    for form, x, name in (("neutral", 3.4, "without charges"), ("two charges", 10.1, "with two charges")):
        atoms = [(r["symbol"], [float(r[k]) for k in ("x_pm", "y_pm", "z_pm")]) for r in rows("Q2", "alanine-in-water", "extract", "places.csv") if r["form"] == form and r["shape_from"] == "water"]
        spot = cluster(c, atoms, *VIEWS[form], 0.95, (x, 4.9), letters=True)
        for i, j in held(atoms):
            c.segment(spot[i][:2], spot[j][:2], color=HYBRID, width=1.0, dash="dashed", layer=0)
        lines(c, x, 1.7, name)
        for i, run in enumerate(("gas", "water")):
            lines(c, x, 1.0 - 0.5 * i, f"in the {'gas' if run == 'gas' else 'smooth water'}: " + num(KJ * (e[form, "water", run] - zero), 0, sign=True) + " kJ/mol", color="muted" if run == "gas" else HYBRID)

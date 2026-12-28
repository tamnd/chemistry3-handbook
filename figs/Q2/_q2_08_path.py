"""The exchange of one chloride ion for the other, from data/Q2/chloride-exchange, for three figures of Q2, Chapter 8."""
from _q2_08 import rows

KJ = 2625.4996
POINTS = {"300": 300, "200": 200, "complex": None, "90": 90, "60": 60, "30": 30, "0": 0}


def places():
    """The difference of the two distances from carbon to chlorine at each point, in pm, and the distance of carbon and chlorine at the pass."""
    p = {r["particle"]: (float(r["carbon_first_chlorine_pm"]), float(r["carbon_second_chlorine_pm"])) for r in rows("Q2", "chloride-exchange", "extract", "places.csv")}
    return {k: p[k][1] - p[k][0] for k in POINTS}, p["0"][0]


def above(run):
    """The energy of each point above the free ion and the free molecule in the same surroundings, in kJ/mol."""
    e = {r["particle"]: float(r["energy_Eh"]) for r in rows("Q2", "chloride-exchange", "extract", "energies.csv") if r["run"] == run}
    return {k: KJ * (e[k] - e["ion"] - e["molecule"]) for k in POINTS}


def curve(run):
    """Both halves of the way: the second one is the mirror image."""
    x, y = places()[0], above(run)
    half = sorted((x[k], y[k]) for k in POINTS)
    return [(-a, b) for a, b in reversed(half) if a > 0.5] + half


def smooth(points, n=12):
    """A curve through all points without a wave of its own (cubic pieces with the slopes of Fritsch and Carlson)."""
    d = [(b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(points, points[1:])]
    m = [d[0]] + [0.0 if u * v <= 0 else 2 * u * v / (u + v) for u, v in zip(d, d[1:])] + [d[-1]]
    out = []
    for (a, b, s, t) in zip(points, points[1:], m, m[1:]):
        h = b[0] - a[0]
        for i in range(n):
            u = i / n
            out.append((a[0] + h * u, a[1] * (1 + 2 * u) * (1 - u) ** 2 + h * s * u * (1 - u) ** 2 + b[1] * u * u * (3 - 2 * u) + h * t * u * u * (u - 1)))
    return out + [points[-1]]

"""Q2, Chapter 8, fig:sur-charges-on-the-wall. The charges that a smooth water puts on the wall around ethanol, from data/Q2/hydration-12."""
from _q2_08 import FULL, INK, MINUS, PLUS, ball, figure, lines, np, num, page, rows, tint

from chb.figlib.models import view

RADIUS = {"H": 120, "O": 152, "C": 185}


@figure("q2-08-charges-on-the-wall", size=(FULL, 3.1), kind="molecule-3d", alt="TODO")
def chart(c):
    page(c, FULL, 3.1)
    atoms = [(r["symbol"], [float(r[k]) for k in ("x_pm", "y_pm", "z_pm")]) for r in rows("Q2", "hydration-12", "extract", "places.csv") if r["molecule"] == "ethanol"]
    s = [a for a, _ in atoms]
    x = np.array([p for _, p in atoms])
    mid = x.mean(axis=0)
    # turn the molecule: the oxygen atom to the right, the hydrogen atom of its O-H group to the front half of the page
    o = s.index("O")
    h = min((i for i in range(len(s)) if s[i] == "H"), key=lambda i: np.linalg.norm(x[i] - x[o]))
    u = x[o] - x[s.index("C")]
    u /= np.linalg.norm(u)
    v = x[h] - x[o]
    v -= u * (u @ v)
    v /= np.linalg.norm(v)
    turn = np.array([u, v, np.cross(u, v)])
    q = view((x - mid) @ turn.T, 0, 0)
    wall = rows("Q2", "hydration-12", "extract", "wall.csv")
    p = view((np.array([[float(r[k]) for k in ("x_pm", "y_pm", "z_pm")] for r in wall]) - mid) @ turn.T, 0, 0)
    dense = np.array([1000 * float(r["charge_e"]) / (float(r["area_bohr2"]) * 0.280028) for r in wall])       # thousandths of e per square angstrom
    k, at = 0.98 / 100, np.array([5.0, 4.1]) - 0.98 / 100 * (p[:, :2].max(axis=0) + p[:, :2].min(axis=0)) / 2
    R = np.array([RADIUS[a] for a in s])
    for i in range(len(s)):
        for j in range(i):
            if np.linalg.norm(x[i] - x[j]) < (165 if "H" not in (s[i], s[j]) else 125) and s[i] + s[j] != "HH":
                c.segment(at + k * q[i, :2], at + k * q[j, :2], color="light", width=3)
    for i in np.argsort(q[:, 2]):
        c.circle(at + k * q[i, :2], 0.14 if s[i] == "H" else 0.24, color="muted", fill="light" if s[i] != "H" else "white", width=0.7)
    print("largest", dense.max(), "smallest", dense.min(), "sum", sum(float(r["charge_e"]) for r in wall), "points", len(wall))
    top = 8.0
    front = 0
    for a, d in sorted(zip(p, dense), key=lambda t: t[0][2]):
        d2 = (q[:, 0] - a[0]) ** 2 + (q[:, 1] - a[1]) ** 2
        high = q[:, 2] + np.sqrt(np.maximum(R ** 2 - d2, 0))
        if np.any((d2 < R ** 2) & (high > a[2] + 3)):
            continue
        front += 1
        c.circle(at + k * a[:2], 0.075, color=None, fill=tint(PLUS if d > 0 else MINUS, 1 - max(0.08, min(1, abs(d) / top))))
    print("points in front", front)
    for i, t in ((o, "O"), (h, "H")):
        c.text(at + k * q[i, :2], t, pos="center", gap=0, color=INK)
    lines(c, 9.6, 6.9, "charge on the wall", pos="right", color="muted", size="footnotesize")
    for i, (d, w) in enumerate(((8, "8 or more"), (4, "4"), (1, "1"), (-1, "−1"), (-4, "−4"), (-8, "−8 or less"))):
        c.circle((9.8, 6.3 - 0.52 * i), 0.16, color=None, fill=tint(PLUS if d > 0 else MINUS, 1 - max(0.08, min(1, abs(d) / top))))
        lines(c, 10.15, 6.3 - 0.52 * i, w, pos="right")
    lines(c, 9.6, 2.95, "thousandths of an elementary", "charge on 100 pm times 100 pm", pos="right", color="muted", size="footnotesize", step=0.38)
    c.path([(0.4, 0.55), (0.4, 0.4), (0.4 + 200 * k, 0.4), (0.4 + 200 * k, 0.55)], color=INK, width=1.0)
    lines(c, 0.55 + 200 * k, 0.45, "200 pm", size="footnotesize", pos="right")

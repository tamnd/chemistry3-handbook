"""O1, Chapter 3, fig:whe-problem-corners. Phenols with one group: the value with the group at place 3, and at place 4."""

from _o1_03 import page, pka, table_of, words

from chb.figlib import figure
from chb.figlib import physics as ph

W, H = 4.3, 2.82
V = {r["acid"]: float(r["pKa"]) for r in table_of("data/O1/acids-o1/extract/problems.csv")}
V |= {f"{n}-nitrophenol": pka(f"{n}-nitrophenol") for n in (3, 4)}
GROUPS = {"methyl": r"$\mathrm{CH_3}$", "methoxy": r"$\mathrm{OCH_3}$", "chloro": "Cl", "bromo": "Br", "cyano": "CN", "nitro": r"$\mathrm{NO_2}$"}
POINT = {t: (V[f"3-{g}phenol"], V[f"4-{g}phenol"]) for g, t in GROUPS.items()}
ZERO = pka("phenol")
assert [round(a - b, 2) for a, b in POINT.values()] == [-0.17, -0.56, -0.30, -0.33, 0.64, 1.20]


@figure("o1-03-problem-two-corners", size=(W, H), kind="graph",
        alt="A graph with the pKa for a group at place 3 to the right and for the same group at place 4 upward, and a dashed line where both are equal. "
            "CH3 is near 10.1 and 10.3, OCH3 near 9.65 and 10.2, Cl near 9.1 and 9.4, Br near 9.0 and 9.35, all above the line. CN is near 8.6 and 8.0 and NO2 "
            "near 8.35 and 7.15, below it. A hollow point on the line at 9.99 is phenol.")
def corners(c):
    page(c, W, H)
    f = ph.Frame(c, (8, 10.5), (7, 10.5), box=(1.1, 1.2, 10.4, 6.3))
    f.axes(x="", y="", xticks=[8, 8.5, 9, 9.5, 10, 10.5], yticks=[7, 7.5, 8, 8.5, 9, 9.5, 10, 10.5])
    c.path([f(8, 8), f(10.5, 10.5)], color="muted", width=1.0, dash="dashed")
    words(c, 0.4, 6.75, r"$\mathrm{p}K_\mathrm{a}$, group at place 4", "ink", "right")
    words(c, 5.75, 0.35, r"$\mathrm{p}K_\mathrm{a}$, group at place 3", "ink")
    for t, p in POINT.items():
        q = f(*p)
        c.circle(q, 0.1, fill="accent", color="white", width=0.5)
        left = t in ("Br", GROUPS["methoxy"], GROUPS["methyl"])
        words(c, q[0] + (-0.2 if left else 0.2), q[1] + 0.2, t, "ink", "left" if left else "right")
    c.circle(f(ZERO, ZERO), 0.11, fill="white", color="ink", width=1.3)
    words(c, f(ZERO, ZERO)[0] + 0.2, f(ZERO, ZERO)[1] - 0.25, "phenol", "mutedtext", "right")

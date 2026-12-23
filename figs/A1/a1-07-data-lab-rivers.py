"""A1, Chapter 7, fig:edt-rivers. The hardness of forty rivers against their calcium, with the rivers of the table named."""

import math

from _a1_07 import ANALYTE, GREY, STRUT, TITRANT, dot, graph, page, rivers

from chb.figlib import FULL, figure

NAMED = {"Derwent": (0.075, 0.2), "Amazon": (0.2, 0.125), "Nile": (0.33, 0.95), "Oder": (0.95, 0.62), "Bengo": (0.55, 1.5), "Danube": (1.6, 1.1), "Volga": (3.1, 2.1),
         "Colorado": (1.55, 3.6), "Jordan": (1.7, 5.6), "Pecos": (5.5, 9.0), "La Plata": (0.12, 0.35)}
ROWS = rivers()
assert set(NAMED) <= {r["river"] for r in ROWS} and all(r["hard"] >= r["ca"] for r in ROWS)
NAMED_HARD = {r["river"]: r["hard"] for r in ROWS}
assert f"{NAMED_HARD['Pecos'] / NAMED_HARD['Derwent']:.0f}" == "57"


@figure("a1-07-data-lab-rivers", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Forty points on axes in powers of ten, calcium from 0.05 to 10 mmol/L to the right and hardness upwards. All points lie on the line of calcium or above it. The Derwent, the Nile, the Bengo and above all the Jordan lie far above the line. "
            "The Oder, the Amazon and the Pecos lie near it.")
def forty(c):
    page(c, FULL, 3.4)
    ticks = [math.log10(t) for t in (0.1, 0.2, 0.5, 1, 2, 5, 10)]
    words = ["0.1", "0.2", "0.5", "1", "2", "5", "10"]
    f = graph(c, (math.log10(0.05), 1), (-1, 1), (1.3, 1.1, 12.6, 7.5), ticks, ticks, x="calcium in mmol/L", y="hardness in mmol/L", xl=words, yl=words)
    c.segment(f(-1, -1), f(1, 1), color=GREY, width=1.4, dash="dashed")
    p = f(math.log10(0.45), math.log10(0.33))
    c.text(p, STRUT + "line without magnesium", pos="right", gap=0, color=GREY)
    for r in ROWS:
        if r["river"] not in NAMED:
            dot(c, f(math.log10(r["ca"]), math.log10(r["hard"])), ANALYTE, 0.085, hollow=True)
    for r in ROWS:
        if r["river"] in NAMED:
            q = f(math.log10(r["ca"]), math.log10(r["hard"]))
            to = f(*(math.log10(v) for v in NAMED[r["river"]]))
            right = to[0] > q[0] + 0.05
            c.segment(q, to, color=TITRANT, width=0.7)
            dot(c, q, TITRANT, 0.11)
            at = (to[0], to[1] + 0.2) if r["river"] == "Derwent" else (to[0] + (0.1 if right else -0.1), to[1])
            c.text(at, STRUT + r["river"], pos="center" if r["river"] == "Derwent" else "right" if right else "left", gap=0, color=TITRANT)

"""Q2, Chapter 8, fig:sur-size-of-the-charge. Where the extra charge sits on the free ion and at the pass, from data/Q2/chloride-exchange."""
from _q2_08 import FULL, INK, MINUS, ball, figure, lines, num, page, rows, tint
from _q2_08_path import places

RADIUS = {"Cl": 181, "C": 185, "H": 120}          # pm: 181 is the ball of the chapter


@figure("q2-08-size-of-the-charge-cloud", size=(FULL, 2.5), kind="structure", alt="TODO")
def chart(c):
    page(c, FULL, 2.5)
    q = {(r["particle"], int(r["atom"])): float(r["charge_e"]) for r in rows("Q2", "chloride-exchange", "extract", "charges.csv") if r["run"] == "B3LYP PCM 78.3553"}
    gas = {(r["particle"], int(r["atom"])): float(r["charge_e"]) for r in rows("Q2", "chloride-exchange", "extract", "charges.csv") if r["run"] == "B3LYP gas"}
    d = places()[1]
    print("chlorine at the pass: in the gas", gas["0", 2], gas["0", 3], "in the body", q["0", 2], q["0", 3], "C to Cl %.1f pm" % d, "long %.0f against %.0f pm" % (2 * d + 362, 362))
    k, y = 0.0078, 3.8
    c.circle((2.6, y), RADIUS["Cl"] * k, color=MINUS, fill=tint(MINUS, 0.35), width=1.0)
    ball(c, (2.6, y), "Cl", 0.36)
    x = 8.8
    for s in (-1, 1):
        c.circle((x + s * d * k, y), RADIUS["Cl"] * k, color=MINUS, fill=tint(MINUS, 0.67), width=1.0)
    for a, b in ((0.05, 107), (-0.05, -107)):
        c.segment((x, y), (x + a, y + b * k), color="muted", width=1.8)
        ball(c, (x + a, y + b * k), "H", 0.18)
    for s in (-1, 1):
        c.segment((x, y), (x + s * d * k, y), color="muted", width=1.8, dash="dashed")
        ball(c, (x + s * d * k, y), "Cl", 0.36)
        lines(c, x + s * d * k, 1.95, num(q["0", 2], 2))
    ball(c, (x, y), "C", 0.3)
    lines(c, 2.6, 1.95, "−1.00")
    lines(c, 2.6, 1.1, "free ion", color="muted")
    lines(c, x, 1.1, "pass", color="muted")
    c.path([(0.3, 0.55), (0.3, 0.4), (0.3 + 200 * k, 0.4), (0.3 + 200 * k, 0.55)], color=INK, width=1.0)
    lines(c, 2.0, 0.45, "200 pm", size="footnotesize", pos="right")

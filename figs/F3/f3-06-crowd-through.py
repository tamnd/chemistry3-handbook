"""F3, Chapter 6, fig:prp-crowd-through. Ten thousand simulated bottles go through the formula."""

from random import Random

from _f3_06 import BOTTLE, MEAN, READ, SPREAD, lasts

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

G = Random(1)
CROWD = [(G.gauss(30, 2), G.gauss(80, 10), G.gauss(5, 2)) for _ in range(10000)]
OUT = sorted(lasts(*b) for b in CROWD)
LOW, MIDDLE, HIGH = OUT[1667], OUT[5000], OUT[8333]
assert f"{LOW:.0f} {MIDDLE:.0f} {HIGH:.0f}" == "209 300 443"


def heap(values, lo, hi, n):
    counts = [0] * n
    for v in values:
        if lo <= v < hi:
            counts[int((v - lo) / (hi - lo) * n)] += 1
    return counts


@figure("f3-06-crowd-through", size=(FULL, 2.7), panels=2, cols=2, aspect="auto", kind="graph",
        alt="Left, three small heaps with the form of a bell: time around 30 days, energy around 80 kilojoules per mole, temperature around 5 degrees. Right, "
            "one heap of the results with its top near 260 days and a long tail to the right. Dashed lines stand at 209 and 443 days, a full line at 300.")
def crowd_through(cs):
    f = ph.Frame(cs[0], (0, 10), (0, 3.3))
    names = ("days at 25 °C", "energy, in kJ/mol", "temperature, in °C")
    for i, (key, name) in enumerate(zip(BOTTLE, names, strict=True)):
        best, u = BOTTLE[key]
        counts = heap([b[i] for b in CROWD], best - 4 * u, best + 4 * u, 24)
        y0 = 2.35 - 1.1 * i
        for k, n in enumerate(counts):
            a, b, h = 0.2 + 0.2 * k, 0.4 + 0.2 * k, 0.72 * n / max(counts)
            cs[0].polygon([f(a, y0), f(b, y0), f(b, y0 + h), f(a, y0 + h)], color=READ, width=0.4, fill=tint(READ, 0.6))
        cs[0].segment(f(0, y0), f(5.2, y0), width=0.8)
        for s in (-2, 0, 2):
            cs[0].text(f(2.6 + 0.6 * s, y0 - 0.14), f"{best + s * u}", size="footnotesize")
        cs[0].text(f(5.6, y0 + 0.3), name, pos="right", gap=0, color=READ)
    cs[0].caption = "what goes in"
    counts = heap(OUT, 0, 1000, 50)
    g = ph.Frame(cs[1], (0, 1000), (0, 1.12 * max(counts)))
    g.axes("", "", xticks=(0, 200, 400, 600, 800, 1000), yticks=(), over=(0, 0))
    for k, n in enumerate(counts):
        inside = LOW <= 20 * k + 10 <= HIGH
        cs[1].polygon([g(20 * k, 0), g(20 * k + 20, 0), g(20 * k + 20, n), g(20 * k, n)], color=SPREAD, width=0.4, fill=tint(SPREAD, 0.5 if inside else 0.85))
    top = max(counts)
    for v, dash in ((LOW, "dashed"), (MIDDLE, None), (HIGH, "dashed")):
        cs[1].segment(g(v, 0), g(v, 1.08 * top), color=MEAN, width=1.1, **({"dash": dash} if dash else {}))
        cs[1].text(g(v + (-12 if v == LOW else 12), 1.05 * top), f"{v:.0f}", pos="left" if v == LOW else "right", gap=0, color=MEAN)
    cs[1].text(g(500, -0.21 * top), "days in the refrigerator")
    cs[1].caption = "what comes out"

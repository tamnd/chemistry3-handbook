"""Q2, Chapter 4, fig:min-two-languages. Ethanol and butane walk from the same start in two languages, and with a rule that begins with no knowledge."""
from _q2_04 import FULL, HYBRID, KJ, SLOPE, STRUT, WAVE, figure, frame, lines, math, page, walk

WALKS = (("inner", HYBRID, "internal names"), ("plain", SLOPE, "$x$, $y$, $z$"), ("learned-from-nothing", WAVE, "$x$, $y$, $z$, equal first guess"))
COUNTS = {"ethanol": (12, 37, 24), "butane": (13, 54, 38)}


@figure("q2-04-same-walk-two-languages", size=(FULL, 3.0), kind="graph",
        alt="Two graphs of the energy above the end against the number of the calculation, with powers of ten. For ethanol the walk with internal names is below 1 kJ/mol after 4 calculations and the two plain ones after 7 and 10. For butane the walk with internal names is there after 8 calculations, and the plain walks after 31 and 32.")
def chart(c):
    page(c, FULL, 3.0)
    for i, name in enumerate(("ethanol", "butane")):
        x0 = 1.55 + 6.25 * i
        f = frame(c, (0, 56), (-2.2, 2.6), (x0, 1.2, x0 + 5.45, 6.25))
        f.axes("", "", xticks=(1, 10, 20, 30, 40, 50), yticks=(-2, -1, 0, 1, 2), yticklabels=["$0.01$", "$0.1$", "$1$", "$10$", "$100$"] if i == 0 else [""] * 5, grid=True, over=0)
        walks = [walk(f"{name}-{w[0]}") for w in WALKS]
        low = min(q["E"] for w in walks for q in w)
        for w, (_, color, _), n in zip(walks, WALKS, COUNTS[name], strict=True):
            assert len(w) == n, (name, len(w))
            p = [f(k + 1, max(-2.2, math.log10(max((q["E"] - low) * KJ, 1e-9)))) for k, q in enumerate(w)]
            last = next((k for k, q in enumerate(p) if q[1] <= f(0, -2.2)[1] + 1e-9), len(p) - 1)
            c.path(p[:last + 1], color=color, width=1.5)
            for q in p[:last]:
                c.point(q, color=color, r=1.3)
        c.text((x0 + 5.35, 6.0), STRUT + name, pos="left", gap=0, halo=True)
        lines(c, x0 + 2.7, 0.42, "number of the calculation")
    c.text((0.3, 7.2), STRUT + "energy above the lowest end, kJ/mol", pos="right", gap=0)
    for x, (_, color, words) in zip((0.4, 4.2, 7.0), WALKS, strict=True):
        c.segment((x, 6.7), (x + 0.5, 6.7), color=color, width=2.0)
        c.text((x + 0.62, 6.7), STRUT + words, pos="right", gap=0, color=color)

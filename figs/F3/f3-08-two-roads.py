"""F3, Chapter 8, fig:two-two-roads. The chance of ten empty gaps from Student's curve and by going through 252 deals."""

from _f3_08 import GAP, OTHER, _rod, deals, gap_of, p_of_t

from chb.figlib import figure
from chb.figlib import physics as ph

PAIRS = []
for b in range(5):
    for name in ("first_percent", "second_percent"):
        v = [round(1000 * float(x[name])) for x in _rod[10 * b:10 * b + 10]]
        one, two = v[:5], v[5:]
        real = abs(sum(two) - sum(one)) / 5
        ways = [abs(g) for g in deals([x / 1.0 for x in one], [x / 1.0 for x in two])]
        assert len(ways) == 252
        count = sum((w > real + 1e-6) + 0.5 * (abs(w - real) <= 1e-6) for w in ways) / 252
        PAIRS.append((p_of_t(gap_of(one, two)[2], 8), count, 82 in two))
PAIRS.sort()
assert (f"{PAIRS[0][0]:.3f}", f"{PAIRS[0][1]:.3f}") == ("0.044", "0.048")
assert any((f"{a:.2f}", f"{b:.2f}") == ("0.34", "0.35") for a, b, _ in PAIRS)
assert all(abs(a - b) < 0.06 for a, b, far in PAIRS if not far)
assert [(f"{a:.2f}", f"{b:.2f}") for a, b, far in PAIRS if far] == [("0.63", "0.87")]


@figure("f3-08-two-roads", size=(3.2, 2.7), aspect="auto", kind="graph",
        alt="A square with the chance from the curve on the lower axis and the chance from the deals on the upright axis, both from "
            "0 to 1. Nine dots lie close to the slanted line of equal values. One dot at 0.63 and 0.87 lies clearly above it.")
def two_roads(c):
    f = ph.Frame(c, (-0.12, 1.05), (-0.12, 1.05))
    c.path([f(0, 1), f(0, 0), f(1, 0)], width=0.8)
    c.path([f(0, 0), f(1, 1)], color=GAP, width=0.8, dash="dashed")
    for v in (0, 0.2, 0.4, 0.6, 0.8, 1.0):
        c.tick(f(v, 0))
        c.text(f(v, 0), f"{v:g}", pos="below", gap=3)
        c.path([f(-0.012, v), f(0, v)], width=0.7)
        c.text(f(-0.012, v), f"{v:g}", pos="left", gap=2)
    for a, b, far in PAIRS:
        c.point(f(a, b), color=OTHER, r=2.4)
        if far:
            c.text(f(a - 0.02, b), "one result", pos="left", color=OTHER, size="footnotesize")
            c.text(f(a - 0.02, b - 0.075), "far away", pos="left", color=OTHER, size="footnotesize")
    c.text(f(0.5, -0.17), "$P$ from the curve", pos="center")
    c.text(f(0.03, 1.0), "$P$ from the deals", pos="right", gap=0)

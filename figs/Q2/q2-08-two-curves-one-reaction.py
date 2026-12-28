"""Q2, Chapter 8, fig:sur-two-curves. The exchange in the gas and in a smooth liquid. Still twin of two-curves-one-reaction."""
from _q2_08 import FULL, HF, HYBRID, WAVE, computed, exchange, figure, frame, lines, num, page
from _q2_08_path import above, curve, places, smooth


@figure("q2-08-two-curves-one-reaction", size=(FULL, 3.5), kind="energy-profile", alt="TODO")
def chart(c):
    page(c, FULL, 3.5)
    gas, wet, mp = curve("B3LYP gas"), curve("B3LYP PCM 78.3553"), curve("MP2 gas")
    print({k: round(v) for k, v in places()[0].items()}, "pass %.1f pm" % places()[1])
    for r in ("B3LYP gas", "MP2 gas", "HF gas", "B3LYP PCM 2", "B3LYP PCM 5", "B3LYP PCM 20", "B3LYP PCM 78.3553", "B3LYP SMD"):
        print(r, {k: round(v, 1) for k, v in above(r).items()})
    top = 20 * (int(max(y for _, y in wet) // 20) + 1)
    low = 20 * int(min(y for _, y in gas + mp + wet) // 20)
    f = frame(c, (-300, 300), (low, top), (1.6, 1.25, 12.9, 6.9))
    f.axes("", "", xticks=(-300, -200, -100, 0, 100, 200, 300), xticklabels=[num(v, 0) for v in (-300, -200, -100, 0, 100, 200, 300)], yticks=range(low, top + 1, 20), over=0)
    c.segment(f(-300, 0), f(300, 0), color="muted", width=0.8)
    for p, col, dash in ((mp, WAVE, "dashed"), (gas, HF, "solid"), (wet, HYBRID, "solid")):
        c.path([f(*q) for q in smooth(p)], color=col, width=1.6, dash=dash)
        for q in p:
            computed(c, f(*q), col, r=2.2)
    lines(c, 11.9, 6.2, "water", color=HYBRID)
    lines(c, 11.9, 5.75, "gas", color=HF)
    lines(c, 11.9, 5.3, "gas, MP2", color=WAVE)
    for x, where in ((2.7, "start"), (7.25, "pass"), (11.8, "end")):
        exchange(c, (x, 7.9), 0.42, where)
    lines(c, 7.25, 0.4, "difference of the two C-Cl distances, pm")
    lines(c, 0.2, 7.2, "kJ/mol", pos="right", size="footnotesize", color="muted")

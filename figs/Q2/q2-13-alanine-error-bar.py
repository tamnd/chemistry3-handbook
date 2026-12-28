"""Q2, Chapter 13, fig:aga-alanine-bar. Each shape of alanine by B3LYP-D4 with its bar, beside MP2 and the study of 2023. The bar is that of Chapter 12."""
from _q2_13 import CM, FULL, HYBRID, INK, SHAPES, WAVE, above, alanine, figure, frame, lines, math, page
from _q2 import by_others, computed

HYB, BEST = above("B3LYP_D4_def2_TZVP_Eh"), above("MP2_def2_TZVP_Eh")
STUDY = {r["shape"]: CM * float(r["E_ChS_cm1"]) for r in alanine("study")}
D = [HYB[n] - BEST[n] for n, _, _ in SHAPES[1:]]
MEAN = sum(D) / len(D)
SPREAD = math.sqrt(sum((x - MEAN) ** 2 for x in D) / (len(D) - 1))
BAR = 2.365 * SPREAD * math.sqrt(1 + 1 / len(D))         # t for seven degrees of freedom, 95 percent
assert len(D) == 8
print("mean", round(MEAN, 2), "spread", round(SPREAD, 2), "bar", round(BAR, 2), {n: (round(HYB[k], 1), round(BEST[k], 1)) for k, n, _ in SHAPES})


@figure("q2-13-alanine-error-bar", size=(FULL, 3.2), kind="graph", alt="TODO")
def chart(c):
    page(c, FULL, 3.2)
    top = 5 * math.ceil((max(max(HYB.values()) + BAR - MEAN, max(BEST.values())) + 1) / 5)
    low = 5 * math.floor((min(HYB[n] - MEAN for n, _, _ in SHAPES[1:]) - BAR) / 5)
    f = frame(c, (0.4, 9.6), (low, top), (1.5, 0.95, 13.2, 6.9))
    f.axes("", "", xticks=(), yticks=tuple(range(low, top + 1, 5)), over=0)
    c.segment(f(0.4, 0), f(9.6, 0), color="muted", width=0.7)
    for k, (n, name, other) in enumerate(SHAPES):
        x = k + 1
        lines(c, f(x, 0)[0], 0.5, name, size="footnotesize")
        if k:
            y = HYB[n] - MEAN
            c.segment(f(x, y - BAR), f(x, y + BAR), color=HYBRID, width=1.4)
            for e in (-BAR, BAR):
                c.segment(f(x - 0.1, y + e), f(x + 0.1, y + e), color=HYBRID, width=1.4)
        computed(c, f(x, HYB[n] - (MEAN if k else 0)), HYBRID)
        computed(c, f(x + 0.24, BEST[n]), WAVE)
        if other:
            by_others(c, f(x - 0.24, STUDY[other]), INK)
    for k, (words, col) in enumerate((("B3LYP-D4 less its mean error", HYBRID), ("MP2", WAVE), ("study of 2023", INK))):
        y = 6.55 - 0.45 * k
        (by_others if k == 2 else computed)(c, (2.0, y), col)
        lines(c, 2.25, y, words, pos="right", color=col, size="footnotesize")
    lines(c, 0.1, 7.35, "energy above shape I, kJ/mol", pos="right", size="footnotesize")

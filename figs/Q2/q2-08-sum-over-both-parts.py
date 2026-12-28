"""Q2, Chapter 8, fig:sur-sum-over-both-parts. The hill in water as a sum of terms, from data/Q2/chloride-exchange."""
from _q2_08 import FORCE, FULL, HF, HYBRID, INK, MEASURED, WAVE, bar, figure, frame, lines, math, num, page, rows
from _q2_08_path import above


def terms():
    w = {r["particle"]: float(r["warm_1_bar_kJ_per_mol"]) for r in rows("Q2", "chloride-exchange", "extract", "warm.csv")}
    bar1 = 0.00831446262 * 298.15 * math.log(24.7896)
    return above("MP2 gas")["0"], above("B3LYP PCM 78.3553")["0"] - above("B3LYP gas")["0"], w["0"] - w["ion"] - w["molecule"], -bar1


@figure("q2-08-sum-over-both-parts", size=(FULL, 3.2), kind="graph", alt="TODO")
def chart(c):
    page(c, FULL, 3.2)
    t = terms()
    print([round(v, 1) for v in t], "sum %.1f" % sum(t), "with B3LYP in the gas %.1f" % (sum(t) - t[0] + above("B3LYP gas")["0"]), "with SMD %.1f" % (sum(t) - t[1] + above("B3LYP SMD")["0"] - above("B3LYP gas")["0"]))
    high = 20 * (int(max(sum(t[:i]) for i in range(1, 5)) // 20) + 1)
    low = 20 * int(min(0, t[0]) // 20)
    f = frame(c, (0, 6), (low, high), (1.5, 1.6, 13.1, 7.2))
    f.axes("", "", xticks=(), yticks=range(low, high + 1, 20), over=0)
    c.segment(f(0, 0), f(6, 0), color="ink", width=0.8)
    s = 0.0
    for i, (v, col) in enumerate(zip(t, (WAVE, HYBRID, FORCE, HF))):
        a, b = sorted((s, s + v))
        bar(c, *f(i + 0.2, a), *f(i + 0.8, b), col)
        c.text((f(i + 0.5, 0)[0], f(0, b)[1]), r"\strut " + num(v, 1, sign=True), pos="above", gap=2, color=col)
        s += v
        if i < 4:
            c.segment(f(i + 0.8, s), f(i + 1.2, s), color="muted", width=0.7)
    bar(c, *f(4.2, 0), *f(4.8, s), INK, k=0.75)
    c.text(f(4.5, s), r"\strut " + num(s, 0), pos="above", gap=2)
    bar(c, *f(5.2, 0), *f(5.8, 111.3), MEASURED, k=0.3)
    c.text(f(5.5, 111.3), r"\strut 111", pos="above", gap=2)
    for i, w in enumerate((("energy", "in the gas"), ("answer of", "the water"), ("loss of", "freedom"), ("1 bar to", "1 mol/L"), ("sum",), ("measured",))):
        lines(c, f(i + 0.5, 0)[0], 1.15, *w, size="footnotesize", step=0.38)
    lines(c, 0.3, 7.7, "kJ/mol", pos="right", size="footnotesize", color="muted")

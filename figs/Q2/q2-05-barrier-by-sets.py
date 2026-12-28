"""Q2, Chapter 5, fig:sad-barrier-sets. The barrier of ammonia in seven sets of functions and by five methods."""
from _q2_05 import BACK, FULL, HF, HYBRID, SLOPE, STRUT, WAVE, ammonia, by_others, computed, figure, frame, page, tint

SETS = ("sto-3g", "6-31g", "6-311++g", "6-31g*", "cc-pvdz", "cc-pvtz", "aug-cc-pvtz")
WORDS = ("STO-3G", "6-31G", "6-311++G", "6-31G*", "cc-pVDZ", "cc-pVTZ", "aug-cc-\npVTZ")
METHODS = (("HF", HF), ("PBE", SLOPE), ("B3LYP", HYBRID), ("MP2", "#0F766E"), ("CCSD(T)", WAVE))
KLOPPER = 1767 * 0.0119626566


@figure("q2-05-barrier-by-sets", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="Open circles for the barrier of ammonia. From left to right stand seven sets of functions, and in each column up to five methods. In the first three columns the circles jump from near zero to more than sixty kilojoules per mole. In the next two they lie near thirty, and in the last two they close in on a horizontal line at 21.")
def chart(c):
    page(c, FULL, 3.2)
    x0, y0, x1, y1 = 1.1, 1.35, 13.0, 7.2
    v = {(r["set"], r["method"]): float(r["barrier_kJ_mol"]) for r in ammonia("barrier")}
    top = 10 * int(max(v.values()) / 10 + 1.2)
    f = frame(c, (0, 7), (0, top), (x0, y0, x1, y1))
    c.polygon([(x0, y0), f(3, 0), f(3, top), (x0, y1)], color="white", fill=tint("#B45309", 0.93), width=0, layer=BACK)
    c.segment((x0, y0), (x1, y0), color="ink", width=0.8)
    c.segment((x0, y0), (x0, y1), color="ink", width=0.8)
    for k in range(0, top + 1, 10):
        c.segment(f(0, k), f(0, k) + (0.1, 0), color="ink", width=0.8)
        c.text(f(0, k) - (0.12, 0), str(k), pos="left", gap=0, size="footnotesize")
    c.text((x0 - 0.15, y1 + 0.4), STRUT + "barrier, kJ/mol", pos="right", gap=0)
    c.path([f(0, KLOPPER), f(7, KLOPPER)], color="ink", width=1.0, dash="dashed")
    by_others(c, f(6.86, KLOPPER), "ink")
    for i, (s, w) in enumerate(zip(SETS, WORDS, strict=True)):
        for j, part in enumerate(w.split("\n")):
            c.text((f(i + 0.5, 0)[0], y0 - 0.3 - 0.36 * j), STRUT + part, size="footnotesize")
        if i:
            c.segment(f(i, 0), f(i, top) - (0, 0.55), color="light", width=0.5)
        for j, (m, color) in enumerate(METHODS):
            if (s, m) in v:
                computed(c, f(i + 0.18 + 0.16 * j, v[s, m]), color, r=2.6)
    c.text((f(1.5, 0)[0], y1 - 0.25), STRUT + "no d functions on N", size="footnotesize", color="muted")
    c.text((f(5, 0)[0], y1 - 0.25), STRUT + "with d functions on N", size="footnotesize", color="muted")
    for j, (m, color) in enumerate(METHODS):
        y = y1 - 0.75 - 0.4 * j
        computed(c, (f(5.45, 0)[0], y + 0.02), color, r=2.6)
        c.text((f(5.45, 0)[0] + 0.25, y), STRUT + m, pos="right", gap=0, color=color)

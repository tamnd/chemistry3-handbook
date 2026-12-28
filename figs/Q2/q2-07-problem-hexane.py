"""Q2, Chapter 7, fig:cnf-problem-hexane. The shares of the shapes of hexane at 298.15 K by three lists of energies. Data: data/Q2/butane-turn, gaps.csv; the reference is from GMTKN55."""
from _q2_07 import EXACT, FIELD, FULL, GREY, XTB, data, figure, page, rect, shares, words

ROWS = (("H_ttt", 1, "no bend"), ("H_gtt", 4, "one at an end"), ("H_tgt", 2, "one in the middle"), ("H_tgg", 4, "two neighbours"), ("H_gtg", 2, "two ends, equal"), ("H_g+t+g-", 2, "two ends, opposite"), ("H_ggg", 2, "three, equal"))
LISTS = (("reference", "reference_kJ_mol", EXACT), ("MMFF94", "MMFF94_kJ_mol", FIELD), ("GFN2-xTB", "GFN2_kJ_mol", XTB))


@figure("q2-07-problem-hexane", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="Bars for the shares of seven kinds of shapes of hexane, in percent, by the reference, MMFF94 and GFN2-xTB. No bend: 21, 29, 22. One bend at an end: 31, 34, 33. One in the middle: 15, 16, 18. Two neighbours: 17, 11, 12. Two ends equal: 6, 5, 7. Two ends opposite: 5, 4, 6. Three equal: 5, 2, 2.")
def hexane(c):
    page(c, FULL, 3.6)
    got = {r["shape"]: r for r in data("butane-turn", "gaps") if r["lowest"] == "H_ttt"}
    out = [shares([(g, 0.0 if s == "H_ttt" else float(got[s][col])) for s, g, _ in ROWS]) for _, col, _ in LISTS]
    assert [round(100 * v, 1) for v in out[1]] == [28.6, 33.9, 15.5, 11.0, 5.4, 3.7, 1.8], out[1]
    x0, w, top = 4.0, 0.245, 8.2
    for k, (_, g, name) in enumerate(ROWS):
        y = top - 1.03 * k
        words(c, x0 - 0.2, y - 0.38, f"{name} ({g})", pos="left", gap=0)
        for j, (_, _, col) in enumerate(LISTS):
            v = 100 * out[j][k]
            rect(c, x0, y - 0.25 * (j + 1), x0 + w * v, y - 0.25 * j, color=col, fill=col, k=0.45, width=0.5)
    c.segment((x0, 1.15), (x0, 8.35), color=GREY, width=0.9)
    for v in range(0, 36, 5):
        c.segment((x0 + w * v, 1.15), (x0 + w * v, 1.0), color=GREY, width=0.8)
        words(c, x0 + w * v, 0.75, str(v))
    c.segment((x0, 1.15), (x0 + w * 36, 1.15), color=GREY, width=0.9)
    words(c, x0 + w * 18, 0.25, "share at 298 K, percent")
    for j, (name, _, col) in enumerate(LISTS):
        rect(c, 9.6, 4.0 - 0.6 * j, 10.0, 4.25 - 0.6 * j, color=col, fill=col, k=0.45, width=0.5)
        words(c, 10.2, 4.13 - 0.6 * j, name, pos="right", gap=0, color=col)

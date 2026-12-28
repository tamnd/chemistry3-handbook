"""Q2, Chapter 12, fig:err-hold-hands. The errors of neighbours that differ by one carbon atom."""
from _q2_12 import ALL, FULL, KINDS, STRUT, count, figure, frame, legend, lines, mark, np, num, page


@figure("q2-12-errors-hold-hands", size=(FULL, 3.4), kind="graph",
        alt="Error of the larger molecule against the error of the smaller one for 44 pairs of neighbours, from minus 6 to 8 kJ/mol, with the line of equal errors. Most points lie near the line, and a few esters do not: esters at the lower left, alcohols at the upper right.")
def chart(c):
    page(c, FULL, 3.4)
    pairs = []
    for k in KINDS:                      # the first molecule of each length in the list, beside the first one with one carbon atom more
        first = {}
        for r in ALL:
            if r["kind"] == k:
                first.setdefault(count(r["formula"], "C"), r)
        pairs += [(first[n], first[n + 1]) for n in first if n + 1 in first]
    x, y = np.array([p["d"] for p, _ in pairs]), np.array([q["d"] for _, q in pairs])
    assert len(pairs) == 44 and abs(np.corrcoef(x, y)[0, 1] - 0.953) < 0.002, (len(pairs), np.corrcoef(x, y)[0, 1])
    f = frame(c, (-6.5, 8), (-6.5, 8), (1.4, 1.3, 8.7, 8.3))
    t = (-6, -4, -2, 0, 2, 4, 6, 8)
    f.axes("", "", xticks=t, yticks=t, xticklabels=[num(v, 0) for v in t], yticklabels=[num(v, 0) for v in t], grid=True, over=0)
    c.path([f(-6.5, -6.5), f(8, 8)], color="ink", width=1.0)
    for a, b in pairs:
        mark(c, f(a["d"], b["d"]), a["kind"])
    lines(c, 5.05, 0.4, "error of the smaller one, kJ/mol")
    lines(c, 9.1, 8.1, "error of the larger one,", "kJ/mol", pos="right", color="muted", size="footnotesize")
    legend(c, 9.3, 5.9, step=0.62)

"""E3, Chapter 7, fig:oil-first-later. Hydroperoxides and aldehydes in a model of an oil that gets older."""

from _e3_07 import FULL, INK, LATE, RAD, ages, dashed, dot, figure, graph, lines, oil, page, words


@figure("e3-07-first-and-later-products", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Two curves against time. The hydroperoxides rise to a top and fall again. The aldehydes start later and only rise. Two "
            "rings on the first curve, one before the top and one after it, lie at the same height on a dashed line. The model has "
            "no units.")
def first_later(c):
    page(c, FULL, 2.8)
    rows = ages(10.0)
    f = graph(c, (0, 10), (0, 1.0), (1.3, 1.1, 11.0, 6.0), [], [], "age of the oil", "amount", down=0.55, grid=False)
    f.trace([t for t, _, _ in rows], [p for _, p, _ in rows], RAD, 2.0)
    f.trace([t for t, _, _ in rows], [a for _, _, a in rows], LATE, 2.0)
    level = 0.3
    top = max(range(len(rows)), key=lambda k: rows[k][1])
    first = min(range(top), key=lambda k: abs(rows[k][1] - level))
    last = min(range(top, len(rows)), key=lambda k: abs(rows[k][1] - level))
    dashed(c, f.P((0, level)), f.P((10, level)))
    for k, name, dx in ((first, "young", -0.75), (last, "old", 0.55)):
        p = f.P(rows[k][:2])
        dot(c, p, "open", INK, 0.13)
        words(c, p[0] + dx, p[1] + 0.35, name)
    lines(c, 12.2, f.P((0, rows[-1][2]))[1], ("aldehydes",), color=LATE)
    lines(c, 12.25, f.P((0, rows[-1][1]))[1] + 0.2, ("hydro-", "peroxides"), color=RAD)
    words(c, 13.3, 6.7, "a model", pos="left", color="mutedtext")

"""E3, Chapter 7, fig:oil-twice. The model oil with four amounts of an antioxidant."""

from _e3_07 import COMPUTED, FAT, FULL, GUARD, RAD, dashed, figure, graph, lag, oil, page, words


@figure("e3-07-twice-as-much-twice-as-late", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Four curves of hydroperoxide against hours. Without antioxidant the curve is steep from the start. With 0.5, 1 and 2 "
            "mmol per litre it stays near zero until 139, 278 and 556 hours and then rises with the same slope.")
def twice(c):
    page(c, FULL, 3.1)
    f = graph(c, (0, 640), (0, 420), (1.5, 1.35, 12.9, 6.6), [0, 100, 200, 300, 400, 500, 600], [0, 100, 200, 300, 400], "time in hours", "hydroperoxide in mmol/L")
    for amount, color, name, at in ((0.0, RAD, "none", (62, 250)), (0.0005, FAT, "0.5", (205, 250)), (0.001, COMPUTED, "1", (350, 250)), (0.002, GUARD, "2", (555, 250))):
        pts = [(t, p) for t, p in oil(amount, 640) if p <= 405]
        f.trace([t for t, _ in pts], [p for _, p in pts], color, 2.0)
        words(c, *f.P(at), name, color=color, pos="right" if amount < 0.002 else "left")
        if amount:
            dashed(c, f.P((lag(amount), 0)), f.P((lag(amount), 60)), color)
    words(c, 12.9, 7.2, "a model; at the curves: antioxidant in mmol/L", pos="left", color="mutedtext")

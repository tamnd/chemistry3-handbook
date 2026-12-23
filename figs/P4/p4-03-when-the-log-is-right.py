"""P4, Chapter 3, fig:hon-when-the-log-is-right. Two kinds of error and the fit that belongs to each."""

from _p4_03 import FORWARD, FULL, HIDDEN, USED, card, frame, left, np, page, tint

from chb.figlib import FILL, figure


@figure("p4-03-when-the-log-is-right", size=(FULL, 2.75), kind="graph",
        alt="At the top the question: how does the error of a reading behave? Left, the same at all times, with a band of one width around a falling "
            "curve: fit the curve, or the line of ln c with the weight c squared. Right, the same percent, with a band that shrinks with the "
            "curve: fit the line of ln c with equal votes.")
def two(c):
    page(c, FULL, 2.75)
    mid = FULL * 2.54 / 2
    card(c, mid - 4.4, 6.05, mid + 4.4, 6.85, color="ink")
    c.text((mid, 6.45), "How does the error of one reading behave?", pos="center")
    ts = np.linspace(0, 40, 90)
    for i, (head, band, words, colour) in enumerate((
            ("the same at all times", lambda y: 0 * y + 9, ("fit the curve, or", "ln c with the weight c²"), USED),
            ("the same percent", lambda y: 0.14 * y, ("fit the line of ln c", "with equal votes"), FORWARD))):
        x = 0.1 + 6.85 * i
        card(c, x, 0.1, x + 6.4, 5.35, color=colour, width=0.9)
        c.arrow((mid + (-1.2 if i == 0 else 1.2), 5.98), (x + 3.2, 5.42), width=1.2, color=colour)
        c.text((x + 3.2, 4.95), head, pos="center", color=colour)
        f = frame(c, (0, 40), (0, 112), (x + 0.75, 1.75, x + 5.6, 4.45))
        f.axes("t", "c", xticks=(), yticks=(), grid=False, over=0.12)
        ys = left(ts, 100, 0.07)
        up, down = ys + band(ys), np.maximum(ys - band(ys), 0)
        c.path([tuple(p) for p in f.pts(ts, up)] + [tuple(p) for p in f.pts(ts, down)][::-1], closed=True, color=HIDDEN, width=0.5,
               fill=tint(HIDDEN, 0.65), layer=FILL)
        f.curve((ts, ys), color=USED)
        for j, w in enumerate(words):
            c.text((x + 3.2, 1.1 - 0.45 * j), w, pos="center")

"""E3, Chapter 9, fig:nos-check-four. Four invented substances with amounts and thresholds."""

from _e3_09 import FULL, GREY, SMELL, figure, page, tint, words

ROWS = (("W", 40, 20), ("X", 0.6, 0.002), ("Y", 5, 10), ("Z", 3, 0.05))


@figure("e3-09-check-order-four", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="A table. W: 40 milligrams per kilogram, threshold 20. X: 0.6, threshold 0.002. Y: 5, threshold 10. Z: 3, threshold 0.05. "
            "The column for the odour activity value is empty.")
def four(c):
    page(c, FULL, 1.95)
    assert [round(a / t, 1) for _, a, t in ROWS] == [2.0, 300.0, 0.5, 60.0]
    middle = (1.5, 4.6, 7.9, 11.4)
    for x, t in zip(middle, ("substance", "amount in mg/kg", "threshold in mg/kg", "odour activity value"), strict=True):
        words(c, x, 4.4, t, color="mutedtext")
    c.segment((0.2, 4.05), (13.2, 4.05), color=GREY, width=0.8)
    for k, (name, a, t) in enumerate(ROWS):
        y = 3.5 - 0.95 * k
        c.rounded_rect(0.2, y - 0.4, 13.2, y + 0.4, 0.1, fill=tint(SMELL, 0.94), color=None)
        words(c, middle[0], y, name, color=SMELL)
        words(c, middle[1], y, f"{a:g}")
        words(c, middle[2], y, f"{t:g}")
        c.segment((middle[3] - 0.6, y - 0.18), (middle[3] + 0.6, y - 0.18), color=GREY, width=0.9, dash="dashed")

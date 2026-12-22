"""F3, Chapter 10, fig:odd-median-by-hand. Five and six readings in order, and the middle of each row."""

from _f3_10 import FLOUR, MID, median, tint

from chb.figlib import WIDE, figure

FIVE, SIX = sorted(FLOUR[12:17]), sorted(FLOUR[12:18])


def row(c, x0, y, values, middle):
    for k, v in enumerate(values):
        mid = k in middle
        x = x0 + 1.6 * k
        c.rounded_rect(x - 0.7, y - 0.35, x + 0.7, y + 0.35, 0.08, width=1.2 if mid else 0.7, color=MID if mid else "muted",
                       fill=tint(MID, 0.85) if mid else "white")
        c.label((x, y), f"{v:.2f}", pos="center", gap=0)
        n = min(k, len(values) - 1 - k)
        if not mid:
            c.label((x, y - 0.35), str(n + 1), pos="below", size="footnotesize", color="muted", gap=3)
    for k in (0, len(values) - 1):
        end = middle[0] if k == 0 else middle[-1]
        s = 1 if k == 0 else -1
        c.arrow((x0 + 1.6 * k, y - 1.0), (x0 + 1.6 * (end - 0.55 * s), y - 1.0), color="muted", width=0.7)


@figure("f3-10-median-by-hand", size=(WIDE, 2.4), kind="drawing",
        alt="Upper row: the five readings 3.03, 3.03, 3.37, 5.28 and 28.95 in boxes, the third one marked as the median, 3.37. Lower row: "
            "the six readings 3.03, 3.03, 3.37, 3.77, 5.28 and 28.95, with the third and fourth marked and their mean, 3.57.")
def median_by_hand(c):
    assert FIVE == [3.03, 3.03, 3.37, 5.28, 28.95] and SIX == [3.03, 3.03, 3.37, 3.77, 5.28, 28.95]
    assert median(FIVE) == 3.37 and abs(median(SIX) - 3.57) < 1e-9
    row(c, 0.8, 3.0, FIVE, [2])
    c.text((4.0, 3.45), "median 3.37", pos="above", color=MID, gap=2)
    row(c, 0, 0, SIX, [2, 3])
    c.text((4.0, 0.45), "median (3.37 + 3.77)/2 = 3.57", pos="above", color=MID, gap=2)

"""F3, Chapter 10, fig:odd-mad-by-hand. The distances of five readings from their median, and the middle one of them."""

from _f3_10 import FAR, FLOUR, MID, READ, mad, median

from chb.figlib import WIDE, figure

FIVE = sorted(FLOUR[12:17])
FAR_AWAY = [round(abs(v - 3.37), 2) for v in FIVE]


@figure("f3-10-mad-by-hand", size=(WIDE, 2.7), kind="drawing",
        alt="Above, a number line from 3 to 6 with dots at 3.03 (two), 3.37, 5.28 and an arrow to 28.95. Lines show the distances from the "
            "median 3.37: 0.34 twice, 1.91 and 25.58. Below, the five distances as bars in order: 0, 0.34, 0.34, 1.91 and "
            "25.58, the last one cut. The third is marked as the MAD.")
def mad_by_hand(c):
    assert median(FIVE) == 3.37 and FAR_AWAY == [0.34, 0.34, 0, 1.91, 25.58] and abs(mad(FIVE) - 0.34) < 1e-9

    def x(v):
        return 3.0 * (v - 3) + 0.4
    top = 3.7
    c.segment((x(2.9), top), (x(6), top), width=0.6)
    for t in (3, 4, 5, 6):
        c.tick((x(t), top))
        c.label((x(t), top), str(t), pos="below", size="footnotesize", tick=True, gap=3)
    c.segment((x(3.37), top - 0.1), (x(3.37), top + 1.45), color=MID, width=1.1)
    c.text((x(3.37), top + 1.45), "median 3.37", pos="above", color=MID, gap=2)
    for v, h in ((3.03, 0.18), (3.03, 0.48), (3.37, 0.18), (5.28, 0.18)):
        c.point((x(v), top + h), color=FAR if v > 5 else READ, r=2.8)
    c.arrow((x(3.37), top + 0.8), (x(5.28), top + 0.8), color="muted", width=0.8)
    c.label((x(4.5), top + 0.8), "1.91", pos="above", gap=2)
    c.arrow((x(3.37), top + 0.8), (x(3.03), top + 0.8), color="muted", width=0.8)
    c.label((x(3.05), top + 0.8), "0.34", pos="above", gap=2)
    c.arrow((x(3.37), top + 1.35), (x(6), top + 1.35), color=FAR, width=0.8)
    c.label((x(5.4), top + 1.35), "25.58", pos="above", color=FAR, gap=2)
    for k, d in enumerate(sorted(FAR_AWAY)):
        y = 2.4 - 0.55 * k
        color = MID if k == 2 else "muted"
        long = min(3.0 * d, 7.4)
        c.label((0, y), str(k + 1), pos="left", size="footnotesize", color="muted", gap=6)
        c.segment((0, y - 0.13), (0, y + 0.13), width=0.6)
        if d:
            c.segment((0, y), (long, y), color=color, width=4.0 if k == 2 else 2.6)
        if d > 20:
            for s in (6.6, 6.75):
                c.segment((s - 0.06, y - 0.17), (s + 0.06, y + 0.17), color="white" if s == 6.6 else "white", width=1.4)
        c.label((long, y), f"{d:.2f}" if d else "0", pos="right", color="ink", gap=5)
        if k == 2:
            c.text((long + 1.1, y), "the middle one is the MAD", pos="right", color=MID, gap=0)

"""F1, Chapter 11, fig:cha-flashes. The first three minutes of the example of Rutherford and Geiger, interval by interval."""

from _f1_11 import HEAVY
from _f1_11b import MINUTES

from chb.figlib import FULL, figure

W, H = 1.35, 1.75


@figure("f1-11-flashes", size=(FULL, 2.6), kind="graph",
        alt="Three rows of eight boxes, one box for each interval. The dots in the boxes are the flashes. First minute: 3, 7, 4, 4, 2, 3, "
            "2, 0, together 25. Second minute: 5, 2, 5, 4, 3, 5, 4, 2, together 30. Third minute: 5, 4, 1, 3, 3, 1, 5, 2, together 24.")
def flashes(c):
    for row, minute in enumerate(MINUTES[:3]):
        y = -H * row
        c.text((-0.2, y + 0.65), f"minute {row + 1}", pos="left", gap=0)
        for i, n in enumerate(minute):
            x = W * i
            c.polygon([(x, y), (x + W, y), (x + W, y + 1.4), (x, y + 1.4)], fill="white", color="muted", width=0.7)
            for j in range(n):
                c.circle((x + W / 2 + (j % 2 - 0.5) * 0.36, y + 0.62 + 0.2 * (j // 2)), 0.085, fill=HEAVY, color="none", width=0)
            c.text((x + W / 2, y + 0.26), str(n), pos="center", size="footnotesize")
        c.text((8 * W + 0.25, y + 0.65), str(sum(minute)), pos="right", gap=0)
    assert [sum(m) for m in MINUTES[:3]] == [25, 30, 24]
    c.text((W / 2, 1.75), "7.5 s", pos="center", size="footnotesize")
    c.text((8 * W + 0.05, 1.75), "in one minute", pos="center", size="footnotesize")

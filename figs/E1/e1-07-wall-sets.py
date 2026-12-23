"""E1, Chapter 7, fig:bak-wall-sets. The steps that make the wall of a wheat bread stiff, on one line of temperature."""

from _e1_07 import page

from chb.figlib import BACK, FULL, figure, tint

H = 2.56
BARS = ((50, 58, "#BE123C", "yeast dies"), (60, 88, "#6B7280", "starch grains drink and swell"), (62, 75, "#1D4ED8", "gluten gets new joints"))
MARKS = ((65, "half of the stretch is gone"), (90, "nearly all of it"))


@figure("e1-07-wall-sets", size=(FULL, H), kind="graph",
        alt="A line of temperature from 20 to 100 degrees with bars. Yeast dies between 50 and 58 degrees. Starch grains swell from 60 degrees on. Gluten gets new joints "
            "between 62 and 75 degrees. Points mark 65 degrees, where half of the stretch is gone, and 90 degrees, where nearly all of it is gone.")
def wall_sets(c):
    page(c, FULL, H, 0.08)

    def f(t, y):
        return 0.4 + 12.5 * (t - 20) / 80, 1.05 + 1.11 * y

    c.path([f(20, 0), (13.3, 1.05)], color="ink", width=0.9, arrow="->")
    for t in range(20, 101, 10):
        c.segment(f(t, 0), f(t, 4.9), color="light", width=0.6, layer=BACK)
        c.text((f(t, 0)[0], 0.8), f"{t}")
    c.text((13.2, 0.25), "temperature in the middle of the loaf (°C)", pos="left", gap=0)
    for (a, b, colour, words), y in zip(BARS, (4.2, 3.2, 2.2), strict=True):
        p, q = f(a, y), f(b, y)
        tip = [(q[0] + 0.6, q[1])] if words.startswith("starch") else []
        c.path([(p[0], p[1] - 0.24), (q[0], q[1] - 0.24), *tip, (q[0], q[1] + 0.24), (p[0], p[1] + 0.24)], closed=True, color=colour, width=0.8, fill=tint(colour, 0.75))
        c.text(p, words, pos="left", gap=4, color=colour)
    for t, words in MARKS:
        c.point(f(t, 1.1), r=2.4)
        c.text(f(t, 1.1), words, pos="left" if t == 65 else "above", gap=5)
    c.text(f(100, 0.45), "at the end the bubbles open", pos="left", gap=3, color="mutedtext")

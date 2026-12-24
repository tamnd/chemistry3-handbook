"""B1, Chapter 8, fig:mmk-check-fit. The misses of three invented fits: without an order, from plus to minus, all on one side."""

from _b1 import page
from _b1_08 import dot, say
from chb.figlib import FULL, figure

MISSES = {"a": (0.012, -0.017, 0.006, 0.019, -0.011, -0.020, 0.015, -0.004),
          "b": (0.022, 0.026, 0.018, 0.009, -0.004, -0.014, -0.023, -0.028),
          "c": (0.011, 0.019, 0.015, 0.024, 0.017, 0.022, 0.026, 0.020)}


@figure("b1-08-check-which-fit", size=(FULL, 2.1), kind="graph",
        alt="Three small graphs with eight misses each along the time. In a they jump above and below the zero line. In b they go from above the line to below it. In c all are above it.")
def draw(c):
    page(c, FULL, 2.1)
    assert abs(sum(MISSES["a"])) < 1e-9 and min(MISSES["c"]) > 0
    y0, h, w = 2.7, 1.55, 3.55
    say(c, (1.35, y0), "0", "left")
    for v in (-0.02, 0.02):
        say(c, (1.35, y0 + h * v / 0.034), f"${v:+.2f}$", "left")
    for k, (name, rows) in enumerate(MISSES.items()):
        x = 1.45 + k * 4.0
        c.polygon([(x, y0 - h), (x + w, y0 - h), (x + w, y0 + h), (x, y0 + h)], fill="#F8FAFB", color="light", width=0.8)
        c.segment((x, y0), (x + w, y0), width=1.0)
        for i, m in enumerate(rows):
            p = (x + w * (i + 0.6) / 8.2, y0 + h * m / 0.034)
            c.segment((p[0], y0), p, color="muted", width=0.8)
            dot(c, p, "ink", 0.1)
        c.text((x + 0.1, y0 + h), rf"\strut\textit{{{name}}}", pos="above", gap=2)
        say(c, (x + w / 2, y0 - h), "time", "below", "mutedtext", gap=3)

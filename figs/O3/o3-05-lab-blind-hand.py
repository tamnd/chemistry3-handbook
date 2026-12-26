"""O3, Chapter 5, fig:hid-lab-blind-hand. The tray, two bowls, a clock and two people, from above."""

from _o3 import GREY, IN, OUT, STRUT, tint
from _o3_05 import page, spread

from chb.figlib import FULL, figure


@figure("o3-05-lab-blind-hand", size=(FULL, 2.45), kind="apparatus",
        alt="A table from above. In the middle a tray with a rim, a cloth and twelve beans. On its right the bowl of the picker, on its left the bowl with waiting beans, at the right edge a phone with a stopwatch. The picker sits below the tray with closed eyes, the second person above it.")
def views(c):
    page(c, FULL, 2.45)
    c.rounded_rect(1.0, 1.15, 13.2, 5.0, 0.2, color="ink", width=1.0, fill=tint(OUT, 0.93))
    c.rounded_rect(3.9, 1.6, 9.1, 4.5, 0.15, color="ink", width=1.6, fill="white")
    c.rounded_rect(4.15, 1.85, 8.85, 4.25, 0.1, color=GREY, width=0.7, dash="dashed")
    beans = spread(12, (4.5, 2.2, 8.5, 3.9), 0.7, seed=4)
    for x, y in beans:
        c.circle((x, y), 0.12, fill=tint(OUT, 0.55), color=OUT, width=0.9)
    for x, t, n in ((2.4, "beans that wait", 9), (10.75, "bowl of the picker", 5)):
        c.circle((x, 3.3), 0.85, fill="white", color="ink", width=1.3)
        for px, py in spread(n, (x - 0.5, 2.8, x + 0.5, 3.8), 0.29, seed=9):
            c.circle((px, py), 0.12, fill=tint(OUT, 0.55), color=OUT, width=0.9)
        c.text((x, 2.12), STRUT + t, size="footnotesize")
    # the ways of the beans
    p = max(beans, key=lambda q: q[0])
    c.path([(p[0] + 0.15, p[1] + 0.12), (9.25, max(p[1], 3.3) + 0.75), (10.15, 3.75)], color=IN, width=1.4, arrow="->")
    c.path([(2.95, 3.95), (3.6, 4.35), (4.45, 3.95)], color=GREY, width=1.3, arrow="->")
    c.rounded_rect(12.25, 2.8, 12.85, 3.85, 0.08, color="ink", width=1.0, fill=tint(GREY, 0.8))
    c.text((12.55, 3.33), "30 s", size="scriptsize")
    c.circle((6.5, 0.62), 0.4, fill=tint(GREY, 0.75), color=GREY, width=1.0)
    c.segment((6.24, 0.72), (6.42, 0.72), color="ink", width=1.2)
    c.segment((6.58, 0.72), (6.76, 0.72), color="ink", width=1.2)
    c.text((7.1, 0.62), STRUT + "picks, with closed eyes", pos="right", gap=0)
    c.circle((6.5, 5.55), 0.4, fill=tint(GREY, 0.75), color=GREY, width=1.0)
    c.text((7.1, 5.6), STRUT + "counts, and puts a bean back for each one", pos="right", gap=0)

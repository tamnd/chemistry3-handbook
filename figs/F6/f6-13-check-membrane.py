"""F6, Chapter 13, fig:nmt-check-membrane. Check question: two pipes with one gram in a litre each, 2 mm and 8 mm."""

from _f6_13 import FULL, GREY, INK, SOFT, WATER, bold, figure, page, rect, say


@figure("f6-13-check-membrane", size=(FULL, 2.1), aspect="auto", kind="story",
        alt="Two pipes beside a scale in millimetres. In pipe A the liquid stands 2 mm above the level outside, in pipe B 8 mm. Under each stands: one gram in a litre. What swims in the vessels is not drawn.")
def membrane(c):
    page(c, FULL, 2.1)
    mm, low = 0.4, 1.1
    for k in range(11):
        c.segment((5.75, low + mm * k), (7.7, low + mm * k), color=SOFT, width=0.6)
        if k % 2 == 0:
            say(c, 6.73, low + mm * k, rf"\colorbox{{white}}{{{k}}}", color=GREY)
    say(c, 6.73, 0.55, "mm", color=GREY)
    for x, name, high in ((3.6, "A", 2), (9.9, "B", 8)):
        rect(c, x - 1.9, 0.75, x + 1.9, low, None, WATER, 0)
        rect(c, x - 0.3, low, x + 0.3, low + mm * high, None, "#A9CFE6", 0)
        for u in (-0.3, 0.3):
            c.segment((x + u, low), (x + u, low + 4.1), color=GREY, width=1.4)
        c.segment((x - 0.3, low + mm * high), (x + 0.3, low + mm * high), color=INK, width=2.0)
        c.segment((x - 1.9, low), (x - 0.3, low), color="#7FA8C4", width=1.0)
        c.segment((x + 0.3, low), (x + 1.9, low), color="#7FA8C4", width=1.0)
        c.segment((x + (0.35 if x < 6 else -0.35), low + mm * high), (5.75 if x < 6 else 7.7, low + mm * high), color=INK, width=0.8, dash="dashed")
        say(c, x + (-1.3 if x < 6 else 1.3), 3.2, bold(name), size="large")
        say(c, x, 0.35, "1 g in a litre, 25 °C")

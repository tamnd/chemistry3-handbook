"""F3, Chapter 1, fig:val-problem-three-instruments. A ruler, a cylinder and a display, to be read."""

from _f3_01 import MEAN, READ, display, tint

from chb.figlib import FULL, figure

BAR, WATER_ML, SHOWN = 34.6, 7.3, "250 g"


@figure("f3-01-problem-three-instruments", size=(FULL, 2.4), panels=3, cols=3, kind="apparatus",
        alt="Three instruments to read. A bar that begins at the zero of a ruler ends a little more than half a step after the mark of 34 "
            "millimetres. Water in a cylinder stands three tenths of a step above the mark of 7 millilitres, at the lowest point of its "
            "surface. A display says 250 g.")
def problem_three_instruments(cs):
    a, b, d = cs
    # (a) the end of the bar, between 30 and 40 mm.
    def x(mm):
        return mm - 30

    a.polygon([(x(29.2), 0.3), (x(BAR), 0.3), (x(BAR), 1.9), (x(29.2), 1.9)], color=READ, width=0.9, fill=tint(READ, 0.6))
    a.segment((x(29.2), 0.25), (x(29.2), 1.95), color="white", width=2.0)
    a.polygon([(x(29.2), 0), (x(40.6), 0), (x(40.6), -2.4), (x(29.2), -2.4)], color=None, fill=tint("muted", 0.88))
    a.segment((x(29.2), 0), (x(40.6), 0), width=0.9)
    for k in range(30, 41):
        long = k % 5 == 0
        a.segment((x(k), 0), (x(k), -1.0 if long else -0.6), width=0.8)
        if long:
            a.text((x(k), -1.6), f"{k}", pos="center")
    a.text((x(38.6), -2.0), "mm", pos="center", size="footnotesize")
    a.text((x(32), 1.1), "bar", pos="center")
    a.caption = "a ruler"
    # (b) the cylinder between 5 and 10 mL.
    b.polygon([(-1.6, 3.6), (1.6, 3.6)] + [(1.6 * u, WATER_ML - 0.0 + 0.55 * u * u) for u in (1, 0.8, 0.6, 0.4, 0.2, 0, -0.2, -0.4, -0.6, -0.8, -1)],
              color=None, fill=tint(READ, 0.7))
    b.path([(1.6 * u / 10, WATER_ML + 0.55 * (u / 10) ** 2) for u in range(-10, 11)], color=READ, width=1.3)
    b.segment((-1.6, 3.6), (-1.6, 9.7), width=1.0)
    b.segment((1.6, 3.6), (1.6, 9.7), width=1.0)
    for k in range(4, 10):
        b.segment((-1.6, k), (-0.7 if k % 5 == 0 else -1.0, k), width=0.8)
        b.text((-1.9, k), f"{k}", pos="left", gap=0)
    b.text((-1.9, 9.75), "mL", pos="left", gap=0, size="footnotesize")
    b.caption = "a cylinder"
    # (c) the display.
    d.rounded_rect(-3, -1.3, 3, 1.3, 0.2, width=1.0, fill=tint("muted", 0.82))
    display(d, 0, 0, SHOWN, w=3.8, h=1.4)
    d.segment((-3.2, 1.7), (3.2, 1.7), width=2.0)
    d.polygon([(-1.6, 1.8), (1.6, 1.8), (1.6, 3.9), (-1.6, 3.9)], color=MEAN, width=0.9, fill=tint(MEAN, 0.7))
    d.text((0, 2.85), "box", pos="center")
    d.caption = "a display"

"""I2, Chapter 9, fig:hsb-slope. Twelve metal ions by the step from fluoride to chloride."""

from _i2_09 import HARD, ORDER, SOFT, STEP, STRUT, ion, page, signed

from chb.figlib import FULL, figure


@figure("i2-09-slope-sorts-the-metals", size=(FULL, 1.75), aspect="auto", kind="graph",
        alt="A line from minus 6 to plus 7 with twelve marks: chromium minus 5.09, iron(III) minus 4.56, tin minus 2.85, copper minus 1.60, manganese minus 1.50, nickel "
            "minus 0.99, cobalt minus 0.96, zinc minus 0.90, lead minus 0.30, cadmium plus 0.78, silver plus 2.91, mercury plus 5.73.")
def slope(c):
    page(c, FULL, 1.75)
    a, b, y = 0.4, 13.05, 1.45
    at = lambda v: a + (b - a) * (v + 6) / 13
    c.segment((a, y), (b, y), width=0.9)
    for v in range(-6, 8, 2):
        c.segment((at(v), y), (at(v), y - 0.09), width=0.9)
        c.label((at(v), y - 0.34), str(v) if v <= 0 else f"+{v}", pos="center", gap=0, tick=True, size="footnotesize")
    c.segment((at(0), y - 0.09), (at(0), y + 1.35), color="muted", width=0.8, dash="dashed")
    places = [0.75, 1.85, 2.95, 4.05, 5.1, 6.15, 7.2, 8.25, 9.3, 10.4, 11.5, 12.6]
    assert len(ORDER) == 12
    for m, x in zip(ORDER, places):
        s = STEP[m]
        hue = HARD if s < 0 else SOFT
        c.path([(at(s), y), (at(s), y + 0.35), (x, y + 1.35), (x, y + 1.55)], color=hue, width=0.8)
        c.circle((at(s), y), 0.09, n=40, fill=hue, color="white", width=0.6)
        c.label((x, y + 2.35), ion(m), pos="center", gap=0, color=hue)
        c.label((x, y + 1.85), signed(s), pos="center", gap=0, color=hue, tick=True, size="footnotesize")
    c.text((at(-6), 0.45), STRUT + "fluoride is held better", pos="right", gap=0, color=HARD)
    c.text((at(7), 0.45), STRUT + "chloride is held better", pos="left", gap=0, color=SOFT)
    c.label((at(0.0), 0.45), "s", pos="center", gap=0)

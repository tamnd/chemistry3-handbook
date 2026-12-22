"""F3, Chapter 4, fig:tru-problem-colour-blank. The displays of a blank, a well and a standard, for a problem."""

from _f3_04 import READ, tint

from chb.figlib import WIDE, figure

ROWS = [("blank", 0.042), ("water of the well", 0.318), ("standard, 10.0 mg/L", 0.502)]
assert round(10 * (0.318 - 0.042) / (0.502 - 0.042), 6) == 6.0
UNIT = 5.6 / 0.55


@figure("f3-04-problem-colour-blank", size=(WIDE, 1.6), kind="graph",
        alt="Three level bars from zero. The blank reaches 0.042, the water of the well 0.318, and the standard with 10.0 "
            "milligrams per litre 0.502.")
def problem_colour_blank(c):
    for k, (name, v) in enumerate(ROWS):
        y = 1.9 - 0.75 * k
        c.polygon([(0, y - 0.25), (v * UNIT, y - 0.25), (v * UNIT, y + 0.25), (0, y + 0.25)], fill=tint(READ, 0.45), color=READ,
                  width=0.8)
        c.text((-0.12, y), name, pos="left", gap=0)
        c.text((v * UNIT + 0.12, y), f"{v:.3f}", pos="right", gap=0)
    c.segment((0, -0.05), (0, 2.3), width=0.8)
    c.segment((0, -0.05), (0.52 * UNIT, -0.05), width=0.6)
    for t in (0, 0.1, 0.2, 0.3, 0.4, 0.5):
        c.segment((t * UNIT, -0.05), (t * UNIT, -0.14), width=0.6)
        c.text((t * UNIT, -0.36), f"{t:.1f}", pos="center", size="footnotesize")
    c.text((0.25 * UNIT, -0.8), "display", pos="center")

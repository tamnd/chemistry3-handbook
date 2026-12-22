"""F3, Chapter 11, fig:man-trumpet. The rule of Horwitz above and below zero, with two trials."""

import math

from _f3_11 import BOTH, IN, OUT, TRIALS, horwitz, tint

from chb.figlib import FULL, figure


@figure("f3-11-trumpet", size=(FULL, 2.7), kind="graph",
        alt="A shape like a trumpet that lies on its side. On the left, for a pure substance, it is 2 percent wide above and below the middle. "
            "It opens to the right, to 45 percent at one microgram in a kilogram. Iodine at 11 percent and cadmium at 8 percent are marked, "
            "iodine a little outside of the curve and cadmium far inside.")
def trumpet(c):
    def x(p):
        return 0.62 * p

    def y(v):
        return 1.35 * v / 50
    c.polygon([(x(p / 10), y(horwitz(10 ** (-p / 10)))) for p in range(0, 91)] + [(x(p / 10), -y(horwitz(10 ** (-p / 10)))) for p in range(90, -1, -1)],
              fill=tint(BOTH, 0.86), color=tint(BOTH, 0.86), width=0.2)
    for sign in (1, -1):
        c.path([(x(p / 10), sign * y(horwitz(10 ** (-p / 10)))) for p in range(0, 91)], color=BOTH, width=1.6)
    c.segment((x(0), 0), (x(9), 0), color="muted", width=0.7, dash="dashed")
    c.segment((x(0), y(-50)), (x(0), y(50)), width=0.6)
    for t in (-40, -20, 0, 20, 40):
        c.tick((x(0), y(t)), direction=(1, 0))
        c.label((x(0), y(t)), (f"+{t}" if t > 0 else str(t)) + r"\,\%", pos="left", size="footnotesize", tick=True, gap=3)
    c.segment((x(0), y(-50)), (x(9), y(-50)), width=0.6)
    for p, words in ((0, "pure"), (2, "10 g"), (4, "100 mg"), (6, "1 mg"), (8, "10 µg"), (9, "1 µg")):
        c.tick((x(p), y(-50)))
        c.text((x(p), y(-50)), words, pos="below", size="footnotesize", gap=5)
    c.text((x(4.5), y(-50) - 0.5), "substance in 1 kg", pos="center")
    for name, color, words, side in (("iodine, tablets", IN, "iodine", 1), ("cadmium, chocolate", OUT, "cadmium", 1)):
        f, s = TRIALS[name]
        p = -math.log10(f)
        for sign in (1, -1):
            c.point((x(p), sign * y(s)), color=color, r=3)
        c.segment((x(p), -y(s)), (x(p), y(s)), color=color, width=0.8)
        c.label((x(p), side * y(s)), rf"\text{{{words}, }}{s:.0f}\,\%", pos="above left" if words == "iodine" else "right", gap=5, color=color)

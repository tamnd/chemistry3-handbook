"""F3, Chapter 11, fig:man-trumpet-on-logs. The rule of Horwitz as a straight line, with four trials."""

import math

from _f3_11 import BOTH, IN, OUT, TRIALS, horwitz, tint

from chb.figlib import FULL, figure


@figure("f3-11-trumpet-on-logs", size=(FULL, 2.7), kind="graph",
        alt="A straight line on two axes with powers. It rises from 2 percent for a pure substance to 45 percent at one microgram in a "
            "kilogram, and it doubles from step to step at 4, 8, 16 and 32. A zone goes from half to twice the line. The two iodine trials lie "
            "in the zone, and the two cadmium trials lie under it.")
def trumpet_on_logs(c):
    def x(p):
        return 0.6 * p

    def y(v):
        return 0.5 * math.log2(v)
    c.polygon([(x(0), y(1)), (x(9), y(horwitz(1e-9) / 2)), (x(9), y(2 * horwitz(1e-9))), (x(0), y(4))], fill=tint("ink", 0.88), color=tint("ink", 0.88),
              width=0.2)
    c.segment((x(0), y(2)), (x(9), y(horwitz(1e-9))), color=BOTH, width=1.8)
    c.segment((x(0), y(1)), (x(0), y(100)), width=0.6)
    for t in (1, 2, 4, 8, 16, 32, 64):
        c.tick((x(0), y(t)), direction=(1, 0))
        c.label((x(0), y(t)), rf"{t}\,\%", pos="left", size="footnotesize", tick=True, gap=3)
    c.segment((x(0), y(1)), (x(9), y(1)), width=0.6)
    for p, words in ((0, "pure"), (2, "10 g"), (4, "100 mg"), (6, "1 mg"), (8, "10 µg")):
        c.tick((x(p), y(1)))
        c.text((x(p), y(1)), words, pos="below", size="footnotesize", gap=5)
        s = 2 ** (1 + p // 2)
        c.point((x(p), y(s)), color=BOTH, r=2)
        if p:
            c.segment((x(p - 2), y(s / 2)), (x(p), y(s / 2)), color=BOTH, width=0.5, dash="dotted")
            c.segment((x(p), y(s / 2)), (x(p), y(s)), color=BOTH, width=0.5, dash="dotted")
    c.text((x(4.5), y(1) - 0.52), "substance in 1 kg", pos="center")
    for name, (f, s) in TRIALS.items():
        color = IN if name.startswith("iodine") else OUT
        pos = {"iodine, tablets": "above left", "iodine, cat food": "above left", "cadmium, chocolate": "below left", "cadmium, peanut butter": "right"}[name]
        c.point((x(-math.log10(f)), y(s)), color=color, r=3)
        c.text((x(-math.log10(f)), y(s)), name, pos=pos, gap=5, size="footnotesize", color=color)

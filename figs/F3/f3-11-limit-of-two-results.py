"""F3, Chapter 11, fig:man-limit-of-two-results. Two reports, and the two limits for the distance of two results."""

from _f3_11 import BOTH, IN, LIMIT_BOTH, LIMIT_IN, OUT, tint

from chb.figlib import FULL, figure


@figure("f3-11-limit-of-two-results", size=(FULL, 1.95), kind="graph",
        alt="An axis from 110 to 180 milligrams per kilogram with two dots, at 124 and 141, and the distance 17 between them. Below, two bars "
            "begin at 124. The bar for the same laboratory is 19 long and the bar for two laboratories is 41 long.")
def limit_of_two_results(c):
    def x(v):
        return 6.2 * (v - 110) / 70
    c.segment((x(110), 0), (x(180), 0), width=0.6)
    for t in range(110, 181, 10):
        c.tick((x(t), 0))
        c.label((x(t), 0), str(t), pos="below", size="footnotesize", tick=True, gap=3)
    c.text((x(145), -0.42), "iodine, mg in 1 kg", pos="center")
    for y, length, color, words in ((0.72, LIMIT_IN, IN, "same laboratory"), (0.32, LIMIT_BOTH, BOTH, "two laboratories")):
        c.polygon([(x(124), y - 0.1), (x(124 + length), y - 0.1), (x(124 + length), y + 0.1), (x(124), y + 0.1)], fill=tint(color, 0.6),
                  color=color, width=0.6)
        c.text((x(124 + length), y), f"{words}: {length:.0f}", pos="right", gap=6, color=color)
    for v, name in ((124, "L115"), (141, "L118")):
        c.segment((x(v), 0), (x(v), 1.2), color="muted", width=0.6, dash="dotted")
        c.point((x(v), 1.2), color=OUT, r=3.2)
        c.text((x(v), 1.2), f"{name}: {v}", pos="above", gap=5)
    c.arrow((x(124) + 0.08, 1.2), (x(141) - 0.08, 1.2), color=OUT, width=0.9, both=True)
    c.text((x(132.5), 1.2), "17", pos="above", gap=3, color=OUT)

"""F4, Chapter 6, fig:dep-answer-crystal. Nine distances across the rings of menthol in a crystal, beside the ideal chair."""

from _f4_06 import BAD, ends, page

from chb.figlib import FULL, figure

RINGS = (("molecule 1", (2.909, 2.969, 2.894)), ("molecule 2", (2.907, 2.977, 2.888)), ("molecule 3", (2.909, 2.963, 2.906)))
LOW, HIGH = 2.86, 3.08


@figure("f4-06-answer-crystal-ring", size=(FULL, 2.0), aspect="auto", kind="graph",
        alt="Nine dots on a scale from 2.86 to 3.08 angstroms, three for each of three molecules of menthol. They lie between 2.89 and "
            "2.98. A line at 2.93 marks the ideal chair and a line at 3.06 the flat hexagon.")
def answer_crystal_ring(c):
    page(c, FULL, 2.0, low=0.0)

    def x(d):
        return 3.0 + 9.8 * (d - LOW) / (HIGH - LOW)

    c.segment((x(LOW), 1.1), (x(HIGH), 1.1), width=0.9)
    for k in range(6):
        d = 2.88 + 0.04 * k
        c.segment((x(d), 1.1), (x(d), 1.0), width=0.8)
        c.text((x(d), 0.75), f"{d:.2f}")
    c.text((x((LOW + HIGH) / 2), 0.25), "distance across the ring, Å", color="mutedtext")
    for d, words, color in ((ends(60), "ideal chair", "accent"), (3.06, "flat hexagon", BAD)):
        c.segment((x(d), 1.1), (x(d), 4.2), color=color, width=1.1, dash="dashed")
        c.text((x(d), 4.5), words, color=color)
    for n, (name, three) in enumerate(RINGS):
        y = 3.6 - 0.85 * n
        c.text((1.35, y), name)
        for d in three:
            c.circle((x(d), y), 0.1, n=24, fill="ink", color=None)

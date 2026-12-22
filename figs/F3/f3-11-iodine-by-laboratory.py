"""F3, Chapter 11, fig:man-iodine-by-laboratory. All results for the iodine, one row for each laboratory."""

from _f3_11 import IN, IODINE, KNOWN, NIST, NIST_U95, OUT, mean, ordered, tint

from chb.figlib import FULL, figure


@figure("f3-11-iodine-by-laboratory", size=(FULL, 3.1), kind="graph",
        alt="Eleven rows, one for each laboratory, on an axis from 90 to 210 milligrams per kilogram. In most rows three dots stand close "
            "together, and the groups lie at different places, from 103 to 148, and L137 far to the right at 204. A band from "
            "124 to 137 marks the certified value.")
def by_laboratory(c):
    def x(v):
        return 5.4 * (v - 90) / 120
    top = 0.27 * 11
    c.polygon([(x(NIST - NIST_U95), 0), (x(NIST + NIST_U95), 0), (x(NIST + NIST_U95), top), (x(NIST - NIST_U95), top)], fill=tint(KNOWN, 0.8),
              color=tint(KNOWN, 0.8), width=0.2)
    c.segment((x(NIST), 0), (x(NIST), top), color=KNOWN, width=0.9)
    c.text((x(NIST), top), "certified by NIST", pos="above", color=KNOWN)
    c.segment((x(90), 0), (x(210), 0), width=0.6)
    for t in range(100, 211, 20):
        c.tick((x(t), 0))
        c.label((x(t), 0), str(t), pos="below", size="footnotesize", tick=True, gap=3)
    c.text((x(150), -0.42), "iodine, mg in 1 kg", pos="center")
    for k, (name, v) in enumerate(ordered(IODINE)):
        y = 0.27 * (k + 0.5)
        color = OUT if name == "L137" else IN
        c.text((x(90), y), name, pos="left", gap=6, size="footnotesize")
        c.segment((x(90), y), (x(210), y), color=tint("ink", 0.85), width=0.3)
        c.segment((x(mean(v)), y - 0.1), (x(mean(v)), y + 0.1), color=color, width=1.0)
        for r in v:
            c.point((x(r), y), color=color, r=2.4)
        c.text((x(210), y), f"{mean(v):.0f}", pos="right", gap=6, size="footnotesize", color=color)
    c.text((x(210), top), "mean", pos="above right", gap=2, size="footnotesize")

"""F3, Chapter 4, fig:tru-four-targets. Four scales as four targets, and their readings on a line."""

from _f3_04 import MEAN, READ, SCALES, TRUE, holes, mean, rings

from chb.figlib import FULL, figure

UNIT, STEP = 1.0, 9.6
WORDS = {"A": "calm and right", "B": "calm and wrong", "C": "restless, mean right", "D": "restless and wrong"}


@figure("f3-04-four-targets", size=(FULL, 2.2), kind="drawing",
        alt="Four targets with five holes each. A: the holes lie close together in the centre. B: close together, but two "
            "rings to the right of the centre. C: far apart, round the centre. D: far apart, round a point to the right "
            "of the centre. Under each target the five readings stand on a line from 98 to 104 grams.")
def four_targets(c):
    for i, name in enumerate(SCALES):
        x = i * STEP
        rings(c, x, 0, UNIT)
        holes(c, name, x, 0, UNIT)
        c.text((x, 4.9), f"{name}: {WORDS[name]}")
        y = -6.0
        c.segment((x - 2.6, y), (x + 4.4, y), width=0.6)
        c.path([(x, y - 0.35), (x, y + 1.1)], color="ink", width=0.8, dash="dashed")
        for t in (98, 100, 102, 104):
            c.tick((x + (t - TRUE) * UNIT, y))
            c.label((x + (t - TRUE) * UNIT, y), str(t), pos="below", size="footnotesize", tick=True)
        for v in SCALES[name]:
            c.point((x + (v - TRUE) * UNIT, y + 0.5), color=READ, r=1.7)
        m = x + (mean(SCALES[name]) - TRUE) * UNIT
        c.polygon([(m, y + 1.05), (m - 0.22, y + 1.55), (m + 0.22, y + 1.55)], fill=MEAN, color=MEAN, width=0.3)

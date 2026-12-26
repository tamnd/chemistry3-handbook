"""F7, Chapter 9, fig:see-sf6. The six places of sulfur hexafluoride: the count and the measurement."""

from _f7 import page, row
from _f7_08 import SIXFOLD, counted
from _f7_09 import INFRARED, RAMAN, lights, places, seen, square, tint

from chb.figlib import FULL, figure


@figure("f7-09-sf6-bands-predicted", size=(FULL, 3.0), kind="graph",
        alt="A table of the six places of sulfur hexafluoride. T1u at 948 and at 616: predicted in the infrared, measured at 947.5 and 615.5. A1g at 774, Eg at 642 and T2g at 525: predicted in Raman light, measured at 773.5, 641.7 and 525. T2u at 347: predicted in neither light, and nothing was measured in one step.")
def table(c):
    page(c, FULL, 3.0)
    infrared, raman = seen("SF6")
    light = lights("Oh")
    for x, words in ((1.0, "place"), (2.6, "row"), (5.2, "infrared, count"), (8.05, "Raman, count"), (11.3, "measured")):
        c.text((x, 7.2), words, size="small", color="mutedtext")
    c.segment((0.2, 6.85), (13.26, 6.85), width=1.0)
    found = {}
    for k, (v, r) in enumerate(sorted(places("SF6"), reverse=True)):
        y = 6.3 - 1.05 * k
        found[r] = found.get(r, 0) + 1
        c.text((1.0, y), f"{v:.0f}")
        c.label((2.6, y), row(r), pos="center")
        hits = []
        for x, on, values, color in ((5.2, r in light[0], infrared, INFRARED), (8.05, r in light[1], raman, RAMAN)):
            near = [q for q in values if abs(q - v) < 2]
            assert bool(near) == on
            if on:
                square(c, (x - 0.65, y - 0.32), (x + 0.65, y + 0.32), color=color, fill=tint(color, 0.82), width=1.0)
            c.text((x, y), "yes" if on else "zero", color=color if on else "mutedtext")
            hits += [(q, "infrared" if color == INFRARED else "Raman", color) for q in near]
        for q, word, color in hits:
            c.text((11.3, y), f"{q:g}, {word}", color=color)
        if not hits:
            c.text((11.3, y), "nothing in one step", size="small", color="mutedtext")
    assert found == counted("Oh", SIXFOLD)["rows"][3]

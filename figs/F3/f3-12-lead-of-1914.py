"""F3, Chapter 12, fig:awt-lead-of-1914. Atomic weights of lead from different ores, measured from 1914 on, with the interval of
elements.yaml. The values: refs/richards1919.yaml (Harvard) and refs/aston1922.yaml (the first and the last, from Vienna)."""

from _f3_12 import HEAVY, LIGHT, MEAN, OTHER, WEIGHT, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

ROWS = ((206.046, "uranium mineral from Morogoro", OTHER), (206.08, "uranium mineral from Norway", OTHER), (206.34, "uranium ore from Australia", OTHER),
        (206.6, "uranium ore from Bohemia", OTHER), (207.19, "ordinary lead", LIGHT), (207.77, "thorium mineral from Ceylon", HEAVY))
WORDS = ("206.046", "206.08", "206.34", "206.6", "207.19", "207.77")
assert [float(w) for w in WORDS] == [r[0] for r in ROWS]
A, B = (float(v) for v in WEIGHT["Pb"]["interval"])
assert ROWS[0][0] < ROWS[1][0] < A < ROWS[2][0] and ROWS[-1][0] < B


@figure("f3-12-lead-of-1914", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="Six atomic weights of lead on an axis from 205.9 to 208.2. Lead from uranium ores has 206.046, 206.08, 206.34 and 206.6, "
            "ordinary lead 207.19, and lead from a thorium mineral 207.77. A band shows the interval of the table, 206.14 to "
            "207.94. The two lowest values lie to the left of it.")
def lead_of_1914(c):
    n = len(ROWS)
    f = ph.Frame(c, (205.85, 209.9), (0, n + 0.2))
    c.polygon([f(A, 0), f(B, 0), f(B, n), f(A, n)], fill=tint(MEAN, 0.86), color=None)
    for t in (206, 206.5, 207, 207.5, 208):
        c.tick(f(t, 0), (0, 1))
        c.label(f(t, 0), f"{t:g}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.path([f(205.85, 0), f(208.2, 0)], width=0.8)
    c.text(f((A + B) / 2, n + 0.35), "interval of the table today", color=MEAN)
    for k, (value, ore, colour) in enumerate(ROWS):
        y = n - k - 0.5
        c.point(f(value, y), color=colour, r=3.2)
        c.text(f(value + 0.05, y), WORDS[k], pos="right", gap=0, color=colour)
        c.text(f(208.4, y), ore, pos="right", gap=0, size="footnotesize")
    c.text(f(208.4, -0.1), "atomic weight of lead", pos="right", gap=0, size="footnotesize")

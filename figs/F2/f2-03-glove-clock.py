"""F2, Chapter 3, fig:eha-glove-clock. One pair, five clocks: ethanol on a thin nitrile glove, with layers, movement and stretch."""

from _f2_03 import LIQUID, clock

from chb.figlib import FULL, figure

BASE = 7                      # minutes for ethanol at rest: chart of Kimberly-Clark, 2015
MOVES = 7.8 / 11.3            # the share that is left when the glove moves: Phalen, Le and Wong, 2014
CASES = [("one glove,", "at rest", 1, 1), ("one glove,", "moving", 1, MOVES), ("over a knuckle,", "moving", 0.8 ** 2, MOVES), ("two gloves,", "at rest", 4, 1), ("two gloves,", "moving", 4, MOVES)]
TIMES = [BASE * square * share for *_, square, share in CASES]
assert [round(t) for t in TIMES] == [7, 5, 3, 28, 19]


@figure("f2-03-glove-clock", size=(FULL, 1.75), kind="graph", aspect="auto",
        alt="Five clock faces of 60 minutes with a filled part from 0 to the time when the first molecules of ethanol are inside a thin nitrile glove. One glove at rest: 7 "
            "minutes. One glove, moving: 5. Stretched over a knuckle and moving: 3. Two gloves at rest: 28. Two gloves, moving: 19.")
def clocks(c):
    c.view(0, 13.4, 0, 4.42)
    for i, ((one, two, _, _), t) in enumerate(zip(CASES, TIMES, strict=True)):
        x = 1.35 + 2.68 * i
        c.text((x, 4.12), f"{t:.0f} min", gap=0, color=LIQUID)
        clock(c, (x, 2.55), 1.12, t / 60, r"\strut " + one)
        c.text((x, 0.45), r"\strut " + two, gap=0)

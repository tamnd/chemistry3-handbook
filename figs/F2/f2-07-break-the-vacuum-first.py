"""F2, Chapter 7, fig:cry-break-the-vacuum. Two ends of a suction filtration: water runs back, or air goes in."""

from _f2_07 import GOOD, PUSH, WATER, falling, flask, hose, plate_funnel, water_pump

from chb.figlib import FULL, figure


@figure("f2-07-break-the-vacuum-first", size=(FULL, 2.75), panels=2, cols=2, kind="apparatus",
        alt="Two suction flasks, each beside a tap with a pump. A: the tap is closed, the hose is still on, blue water stands in the hose, and an arrow and drops show how it runs into the "
            "filtrate. B: the tap still runs, the hose hangs loose from the pump, and an arrow shows air that goes into the open side arm of the flask.")
def ends(a, b):
    for k, good in ((a, False), (b, True)):
        k.view(-5.0, 16.4, -0.8, 16.0)
        plate_funnel(k, (0, 10.5))
        arm, _ = flask(k, (0, 0), level=2.3 if good else 3.4)
        out = water_pump(k, (12.6, 8.6), on=good)
        if good:
            hose(k, [out, (9.4, 9.4), (8.2, 7.2), (8.0, 4.6)])
            k.arrow((7.6, 9.3), (3.8, 9.3), color=GOOD, width=1.8)
            k.text((5.4, 9.8), "air", pos="above", gap=2, color=GOOD)
        else:
            line = [arm, (5.6, 8.4), (8.0, 8.5), out]
            hose(k, line, 4.4)
            hose(k, line, 2.4, WATER)
            k.arrow((8.6, 7.4), (4.6, 7.4), color=PUSH, width=1.8)
            k.text((6.8, 6.9), "water", pos="below", gap=2, color=PUSH)
            for p in ((1.0, 8.2), (0.95, 6.9), (0.95, 5.4)):
                falling(k, p, 0.27)
    a.caption = "tap first"
    b.caption = "hose first"

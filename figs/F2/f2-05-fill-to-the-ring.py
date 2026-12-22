"""F2, Chapter 5, fig:mak-fill-to-the-ring. The same four drops too many, 0.2 mL, in the necks of three flasks, on one scale."""

from _f2_05 import DEEP, PUSH, WATER, rise, tint

from chb.figlib import FULL, figure

EXTRA = 0.2                                                     # mL
FLASKS = ((10, 0.7), (100, 1.2), (1000, 2.0))                   # mL, and the inner width of the neck in cm

assert [round(rise(EXTRA, w), 1) for _, w in FLASKS] == [5.2, 1.8, 0.6]
assert [round(100 * EXTRA / (v + EXTRA), 2) for v, _ in FLASKS] == [1.96, 0.2, 0.02]


@figure("f2-05-fill-to-the-ring", size=(FULL, 2.5), panels=3, kind="apparatus",
        alt="The necks of three flasks on one scale, each filled 0.2 millilitres above its ring. In the flask of 10 millilitres the water stands 5.2 millimetres too high and the "
            "concentration is 2 percent too low. In the flask of 100 millilitres it is 1.8 millimetres and 0.2 percent, and in the flask of 1000 millilitres 0.6 millimetres and 0.02 percent.")
def fill_to_the_ring(*cs):
    for c, (volume, w) in zip(cs, FLASKS, strict=True):
        c.view(-1.75, 1.75, -1.95, 1.55)
        r, h = w / 2, rise(EXTRA, w) / 10
        c.path([(-r, -1.2), (r, -1.2), (r, 0), (-r, 0)], closed=True, color=None, fill=DEEP)
        c.path([(-r, 0), (r, 0), (r, h), (-r, h)], closed=True, color=None, fill=tint(PUSH, 0.35))
        c.segment((-r, h), (r, h), color=WATER, width=0.8)
        for s in (-1, 1):
            c.segment((s * r, -1.2), (s * r, 1.3), width=1.0)
        c.segment((-1.3 * r, 0), (1.3 * r, 0), width=1.2)
        c.text((r + 0.25, h / 2), f"{10 * h:.1f} mm", pos="right", color=PUSH)
        c.text((0, -1.3), f"{100 * EXTRA / (volume + EXTRA):.1g} \\% too low", pos="below")
        c.caption = f"{volume} mL"

"""F2, Chapter 5, fig:mak-last-ten-drops. A stream first, drops at the end, and how far one, five and ten drops lift the level."""

from _f2_05 import DEEP, PALE, PUSH, WATER, dropper, falling, rise, wash_bottle

from chb.figlib import FULL, figure

DROP, NECK = 0.05, 1.2                                           # mL, cm
assert [round(rise(n * DROP, NECK), 1) for n in (1, 5, 10)] == [0.4, 2.2, 4.4]


def neck(c, level, low=-2.4, high=3.6, r=NECK / 2):
    """The neck round its ring at 0, filled up to `level`."""
    c.path([(-r, low), (r, low), (r, level), (-r, level)], closed=True, color=None, fill=DEEP)
    c.segment((-r, level), (r, level), color=WATER, width=0.8)
    for s in (-1, 1):
        c.segment((s * r, low), (s * r, high), width=1.0)
    c.segment((-1.35 * r, 0), (1.35 * r, 0), width=1.2)


@figure("f2-05-last-ten-drops", size=(FULL, 2.9), panels=3, share=False, kind="story",
        alt="Three pictures of the neck of a flask. In the first a wash bottle sends a stream down the wall, and the level is one centimetre below the ring. In the second a dropper "
            "lets a drop fall, and the level is just below the ring. The third is a larger view: one drop lifts the level by 0.4 millimetres, five by 2.2 and ten by 4.4.")
def drops(a, b, d):
    a.view(-3.6, 7.0, -3.0, 7.8)
    neck(a, -1.0)
    tip = wash_bottle(a, (5.6, -1.6), w=2.8, h=5.2)
    a.path([tip, (tip[0] - 0.6, tip[1] - 0.05), (0.75, 4.1), (0.5, 3.4), (0.5, -0.95)], color=PALE, width=2.0)
    a.path([(-1.0, -1.0), (-1.35, -1.0), (-1.35, 0), (-1.0, 0)], width=0.7, color="muted")
    a.text((-1.5, -0.5), "1 cm", pos="left", gap=1, color="muted")
    a.caption = "a stream"
    b.view(-4.9, 4.9, -3.0, 7.8)
    neck(b, -0.25)
    dropper(b, (0, 2.6), length=5.0, fill=PALE)
    falling(b, (0, 1.2))
    b.caption = "drops"
    k = 9.0                                                       # ten drops drawn 4.0 units high
    d.view(-2.4, 7.6, -1.7, 5.4)
    top = k * rise(10 * DROP, NECK) / 10
    d.path([(-2.0, -1.2), (2.0, -1.2), (2.0, 0), (-2.0, 0)], closed=True, color=None, fill=DEEP)
    for n in range(10):
        y0, y1 = top * n / 10, top * (n + 1) / 10
        d.path([(-2.0, y0), (2.0, y0), (2.0, y1), (-2.0, y1)], closed=True, color=WATER, fill=PALE, width=0.4)
    for s in (-1, 1):
        d.segment((s * 2.0, -1.2), (s * 2.0, 5.0), width=1.0)
    for n in (1, 5, 10):
        d.segment((2.1, top * n / 10), (2.5, top * n / 10), color=PUSH, width=0.9)
        d.text((2.55, top * n / 10), f"{n} drop{'s' * (n > 1)}, {rise(n * DROP, NECK):.1f} mm", pos="right", color=PUSH)
    d.caption = "one, five and ten"

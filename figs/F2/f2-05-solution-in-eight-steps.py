"""F2, Chapter 5, fig:mak-eight-steps. The eight steps from the salt to the solution, each with the thing that it protects."""

import math

from _f2_05 import DEEP, PALE, PUSH, crumbs, dropper, falling, flask, funnel, liquid, neck_only, on_its_head, outline_of, rod, scale, tilted, wash_bottle

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

STEPS = [("weigh", "the amount"), ("dissolve", "no lump stays"), ("wait", "the temperature"), ("pour", "no drop outside"),
         ("rinse", "the last of the salt"), ("fill", "room for the drops"), ("drop by drop", "the volume"), ("turn it ten times", "the same all over")]


def window(c, x, y, h):
    """A window h high with its lower left corner at (x, y), in the shape of the panel."""
    c.view(x, x + 0.92 * h, y, y + h)


def beaker(c, at, z, fill):
    """A beaker of 100 mL that is filled z cm high."""
    b = ch.glass.beaker(c, at, 100)
    liquid(c, b, z, fill=fill)
    return b


@figure("f2-05-solution-in-eight-steps", size=(FULL, 3.6), panels=8, cols=4, share=False, kind="story",
        alt="Eight pictures in order. Weigh the salt on a balance. Dissolve it in a beaker with a rod. Wait until it is as warm as the room. Pour it along the rod "
            "through a funnel into the flask. Rinse the beaker, and the rinse goes in too. Fill with water to one centimetre below the ring. Add drops up to the ring. "
            "Close the flask and turn it over ten times.")
def eight(*cs):
    for c, (verb, why) in zip(cs, STEPS, strict=True):
        c.caption = verb
    a, b, w, p, r, f, d, t = cs

    a.view(-2.6, 2.6, -1.1, 4.5)
    top = scale(a, 0, 0, "2.19 g", w=4.4, h=1.35)
    a.path([(-1.0, top + 0.45), (-0.72, top), (0.72, top), (1.0, top + 0.45)], width=1.0)
    crumbs(a, 0, top + 0.05, 1.15, 0.42)

    window(b, -5.5, -2.3, 12.4)
    beaker(b, (0, 0), 3.0, PALE)
    crumbs(b, 0.2, 0.05, 2.2, 0.5)
    rod(b, (-0.9, 0.5), (2.6, 9.6), 0.15)

    window(w, -5.5, -2.3, 12.4)
    beaker(w, (-0.8, 0), 3.1, DEEP)
    w.path([(3.9, 1.2), (4.3, 1.2), (4.3, 8.6), (3.9, 8.6)], closed=True, fill="white", width=0.8)
    w.segment((4.1, 1.2), (4.1, 4.4), color=PUSH, width=1.6)
    w.circle((4.1, 0.9), 0.5, fill=PUSH, color="ink", width=0.7)
    w.text((4.1, 8.7), "20 °C", pos="above", gap=1, size="footnotesize")

    window(p, -8.6, 7.6, 18.6)
    neck_only(p, (-1.8, 0), 11.2)
    funnel(p, (-1.8, 13.0), w=2.5, stem=1.8)
    rod(p, (-0.3, 15.0), (1.9, 22.4), 0.15)
    p.segment((1.02, 19.9), (-0.45, 15.0), color=DEEP, width=2.2)
    tilted(p, (1.2, 20.1), 62, w=4.6, h=5.6)

    window(r, -8.6, 7.6, 18.6)
    neck_only(r, (-1.8, 0), 11.2)
    funnel(r, (-1.8, 13.0), w=2.5, stem=1.8)
    r.segment((1.05, 19.9), (-0.45, 15.2), color=PALE, width=2.6)
    tilted(r, (1.2, 20.1), 84, w=4.6, h=5.6, fill=PALE)
    rod(r, (-0.3, 15.0), (1.9, 22.4), 0.15)
    r.text((-4.4, 21.4), "twice", gap=1)

    window(f, -5.6, -3.7, 20.4)
    flask(f, (0, 0), 100, over=-1.0, fill=DEEP)
    tip = wash_bottle(f, (8.3, 6.2), w=3.0, h=5.6)
    f.path([tip, (tip[0] - 1.4, tip[1] - 0.05), (tip[0] - 2.1, tip[1] - 0.5), (0.52, 9.5)], color=PALE, width=1.6)

    window(d, -4.4, 4.6, 10.2)
    neck_only(d, (0, 0), 6.1, level=outline_of(100)[1] - 0.35)
    dropper(d, (0, 12.0 - 0.6), length=6.0, fill=PALE)
    falling(d, (0, 10.2))

    window(t, -8.3, -3.4, 17.6)
    on_its_head(t, (0, 0.6))
    t.path([(4.0 + 1.6 * math.cos(math.radians(u)), 6.4 + 3.4 * math.sin(math.radians(u))) for u in range(-80, 81, 8)], arrow="->", width=1.1)

    for c, (verb, why) in zip(cs, STEPS, strict=True):
        x0, x1, y0, y1 = c.window
        c.text(((x0 + x1) / 2, y0), why, pos="above", gap=1, color="muted", size="small")

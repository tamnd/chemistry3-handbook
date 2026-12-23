"""E1, Chapter 11, fig:led-broken-lamp. Four steps after an old tube has broken, in the order of the poison centre (poisoncontrolcfl2026)."""

from _e1 import page, polar
from _e1_11 import box, words

from chb.figlib import FULL, figure, tint


@figure("e1-11-broken-lamp", size=(FULL, 2.0), kind="story",
        alt="Four pictures in order. 1: a person goes out of a door. 2: an open window. 3: a clock that shows 15 minutes. 4: a sheet of stiff paper pushes pieces "
            "of glass, beside a jar with a lid.")
def broken(c):
    page(c, FULL, 2.0)
    names = (["everybody", "goes out"], ["open the", "window"], ["wait", "15 minutes"], ["stiff paper,", "tape, a closed jar"])
    for k, name in enumerate(names):
        x = 1.67 + 3.37 * k
        c.rounded_rect(x - 1.55, 1.35, x + 1.55, 4.85, 0.15, color="muted", width=0.8)
        c.circle((x - 1.2, 4.5), 0.24, fill="ink", color=None)
        c.text((x - 1.2, 4.5), str(k + 1), color="white")
        words(c, x, 0.68, name)
        if k < 3:
            c.arrow((x + 1.57, 3.1), (x + 1.81, 3.1), width=1.0)
    x = 1.67
    box(c, x + 0.1, 1.6, x + 1.2, 4.2, fill="#FDE9CF")
    c.path([(x + 0.1, 1.6), (x + 0.1, 4.2), (x - 0.25, 4.0), (x - 0.25, 1.4)], closed=True, color="ink", width=0.8, fill="#D6B98C")
    c.circle((x + 0.65, 3.45), 0.22, fill="#3F3F46", color=None)
    c.path([(x + 0.65, 3.2), (x + 0.68, 2.45)], color="#3F3F46", width=5.0)
    for q in ((0.35, 1.75), (0.95, 1.8)):
        c.segment((x + 0.68, 2.5), (x + q[0], q[1]), color="#3F3F46", width=3.0)
    for q in ((0.35, 2.7), (0.98, 2.75)):
        c.segment((x + 0.66, 3.1), (x + q[0], q[1]), color="#3F3F46", width=2.2)
    c.arrow((x - 1.15, 2.5), (x - 0.45, 2.5), width=1.4)
    x += 3.37
    box(c, x - 0.6, 1.8, x + 0.6, 4.1, fill="#E0F2FE", width=1.2)
    c.path([(x - 0.6, 1.8), (x - 0.6, 4.1), (x - 1.25, 3.85), (x - 1.25, 1.55)], closed=True, color="ink", width=1.0, fill="white")
    c.path([(x + 0.6, 1.8), (x + 0.6, 4.1), (x + 1.25, 3.85), (x + 1.25, 1.55)], closed=True, color="ink", width=1.0, fill="white")
    for y in (2.4, 2.95, 3.5):
        c.arrow((x - 0.4, y), (x + 0.4, y), color="#0369A1", width=1.1)
    x += 3.37
    p = (x, 2.95)
    c.path([p] + [polar(p, 90 - 3 * i, 1.0) for i in range(31)], closed=True, color=None, fill="#FCD34D")
    c.circle(p, 1.1, color="ink", width=1.3)
    for a in range(0, 360, 30):
        c.segment(polar(p, a, 0.95), polar(p, a, 1.08), width=0.9)
    c.arrow(p, polar(p, 0, 0.85), width=1.4)
    x += 3.37
    for dx, dy, a in ((-1.0, 1.75, 15), (-0.7, 1.7, 70), (-0.85, 2.0, 130), (-0.45, 1.85, 40)):
        q = (x + dx, dy)
        c.path([polar(q, a, 0.17), polar(q, a + 130, 0.15), polar(q, a + 230, 0.12)], closed=True, color="ink", width=0.6, fill="#E0F2FE")
    c.path([(x - 0.25, 1.6), (x + 0.05, 1.6), (x - 0.1, 2.9), (x - 0.4, 2.9)], closed=True, color="ink", width=0.9, fill="#FEF3C7")
    c.rounded_rect(x + 0.4, 1.6, x + 1.3, 2.85, 0.1, color="ink", width=1.0, fill="#F1F5F9")
    box(c, x + 0.45, 2.85, x + 1.25, 3.1, fill="#71717A")
    c.circle((x + 0.2, 3.9), 0.36, fill=tint("#CA8A04", 0.4), color="ink", width=0.9)
    c.circle((x + 0.2, 3.9), 0.17, fill="white", color="ink", width=0.8)
    c.path([(x + 0.2, 3.54), (x + 0.95, 3.54), (x + 0.95, 3.62), (x + 0.3, 3.62)], closed=True, color="ink", width=0.6, fill=tint("#CA8A04", 0.4))

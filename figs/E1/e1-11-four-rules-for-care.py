"""E1, Chapter 11, fig:led-four-rules-for-care. Four rules, each as a picture and three words."""

from _e1 import page, polar
from _e1_11 import LIGHT, battery, cross, phone, plug, tick, words

from chb.figlib import FULL, figure

SIGN = 0.26


@figure("e1-11-four-rules-for-care", size=(FULL, 1.95), kind="drawing",
        alt="Four pictures. A phone in the sun, crossed out: cool, not frozen. A battery that is half full, with a tick: not full for weeks. A phone with its "
            "charger, with a tick: the right charger. A phone that is bent, crossed out: no force.")
def rules(c):
    page(c, FULL, 1.95)
    names = (["cool, but", "not frozen"], ["not full", "for weeks"], ["the right", "charger"], ["no force", ""])
    for k, name in enumerate(names):
        x = 1.67 + 3.37 * k
        c.rounded_rect(x - 1.55, 1.25, x + 1.55, 4.75, 0.15, color="muted", width=0.8)
        words(c, x, 0.62 if name[1] else 0.83, [n for n in name if n])
    x = 1.67
    phone(c, x - 0.35, 2.55, 1.9)
    c.circle((x + 0.75, 4.0), 0.34, fill="#FDE68A", color=LIGHT["warm"], width=1.0)
    for a in range(0, 360, 45):
        c.segment(polar((x + 0.75, 4.0), a, 0.42), polar((x + 0.75, 4.0), a, 0.58), color=LIGHT["warm"], width=1.0)
    cross(c, x + 0.95, 1.8, SIGN)
    x += 3.37
    battery(c, x - 0.95, 2.65, x + 0.8, 3.5, share=0.5)
    c.text((x - 0.05, 3.95), r"\strut half full")
    tick(c, x + 0.95, 1.8, SIGN)
    x += 3.37
    phone(c, x + 0.45, 3.1, 1.9)
    plug(c, x - 0.95, 2.0, 0.42)
    c.path([(x - 1.37, 2.0), (x - 1.42, 2.6), (x - 0.7, 2.75), (x - 0.4, 1.75), (x + 0.45, 1.75), (x + 0.45, 2.15)], color="ink", width=1.2, smooth=True)
    tick(c, x + 1.15, 1.8, SIGN)
    x += 3.37
    # a phone from its edge, bent
    n = 24
    up = [(x - 1.1 + 2.2 * i / n, 3.35 - 0.55 * (2 * i / n - 1) ** 2) for i in range(n + 1)]
    c.path(up + [(a, b - 0.24) for a, b in reversed(up)], closed=True, color="ink", width=0.9, fill="#3F3F46")
    for s in (-1, 1):
        c.arrow((x + 0.98 * s, 3.9), (x + 0.98 * s, 3.15), width=1.4)
    cross(c, x + 0.95, 1.8, SIGN)

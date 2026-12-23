"""O1, Chapter 7, fig:hil-can-you-bottle-it. A pass, a shallow valley and a deep valley, and what can be known about each."""

from _o1_07 import HILL, STRUT, WARM, page, tint, way

from chb.figlib import FULL, figure

ROWS = (("a pass", ("never seen for", "itself; its height", "from the rate"), "no"),
        ("a shallow valley", ("some picoseconds:", "seen by a flash", "of light"), "no"),
        ("a deep valley", ("a crystal, with", "lengths and angles", "from X-rays"), "yes"))


@figure("o1-07-can-you-bottle-it", size=(FULL, 2.7), kind="drawing",
        alt="Three columns. A pass is never seen for itself, its height comes from the rate, and it cannot be bottled. A shallow valley lives some picoseconds and is seen by "
            "a flash of light, and it cannot be bottled. A deep valley gives a crystal with measured lengths and angles, and it can be bottled.")
def three(c):
    page(c, FULL, 2.7)
    for n, (name, known, bottle) in enumerate(ROWS):
        x = 0.1 + 4.45 * n
        c.rounded_rect(x, 0.1, x + 4.3, 6.7, 0.1, color="light", width=0.8)
        c.text((x + 2.15, 6.3), STRUT + name, pos="center", color=HILL)
        base = 4.2
        if n == 0:
            way(c, (x + 0.75, x + 2.15, x + 3.55), (base, base + 1.35, base - 0.2), half=0.4)
            spot = (x + 2.15, base + 1.35)
        else:
            deep = base + 0.75 if n == 1 else base - 0.45
            way(c, (x + 0.6, x + 1.4, x + 2.15, x + 2.9, x + 3.7), (base, base + 1.35, deep, base + 1.2, base - 0.2), half=0.3)
            spot = (x + 2.15, deep)
        c.circle((spot[0], spot[1] + 0.17), 0.13, color=WARM, width=0.9, fill=tint(WARM, 0.4))
        for k, t in enumerate(known):
            c.text((x + 2.15, 3.05 - 0.43 * k), STRUT + t, pos="center")
        c.text((x + 2.15, 1.2), STRUT + "in a bottle?", pos="center", color="mutedtext")
        c.text((x + 2.15, 0.65), STRUT + bottle, pos="center", color=HILL if bottle == "yes" else WARM)

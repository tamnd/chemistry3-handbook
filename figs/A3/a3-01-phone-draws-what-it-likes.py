"""A3, Chapter 1, fig:ins-phone-draws. Four things that a phone changes by itself, and what helps against each."""

from _a3 import DISTURB, RIGHT, STRUT, page, tint
from _a3_01 import grey
from chb.figlib import FULL, figure

ROWS = (("brightness", ("It makes a dark", "scene brighter."), ("A white field", "in each picture.")),
        ("white", ("It makes a yellow", "light look white."), ("The same light", "for all pictures.")),
        ("edges", ("It draws each edge", "stronger."), ("You read the middle", "of a field.")),
        ("grain", ("It smooths and adds", "several pictures."), ("No filter. You take", "the mean of a field.")))


@figure("a3-01-phone-draws-what-it-likes", size=(FULL, 2.4), kind="drawing",
        alt="Four columns. Brightness: the phone makes a dark scene brighter; a white field in each picture helps. White: it makes a yellow light look white; the "
            "same light for all pictures helps. Edges: it draws each edge stronger; you read the middle of a field. Grain: it smooths and adds several pictures; no "
            "filter and the mean of a field help.")
def phone(c):
    page(c, FULL, 2.4)
    w, gap = 3.2, 0.153
    for k, (name, does, helps) in enumerate(ROWS):
        a = 0.1 + k * (w + gap)
        m = a + w / 2
        c.rounded_rect(a, 2.05, a + w, 5.95, 0.12, color=DISTURB, width=0.9, fill=tint(DISTURB, 0.95))
        c.rounded_rect(a, 0.15, a + w, 1.85, 0.12, color=RIGHT, width=0.9, fill=tint(RIGHT, 0.93))
        c.text((m, 5.55), STRUT + name, color=DISTURB)
        x, y = m - 1.05, 4.0
        if k == 0:
            pair = ((grey(70),), (grey(150),))
        elif k == 1:
            pair = (("#F3E3B3",), ("#F4F4F4",))
        elif k == 2:
            pair = ((grey(120), grey(200)), (grey(120), grey(70), grey(245), grey(200)))
        else:
            pair = (tuple(grey(v) for v in (150, 110, 170, 125, 160, 120)), (grey(139),))
        for j, inks in enumerate(pair):
            u, wide = x + 1.2 * j, 0.9
            cut = {1: (0, 1), 2: (0, 0.5, 1), 4: (0, 0.36, 0.5, 0.64, 1)}.get(len(inks)) or tuple(i / len(inks) for i in range(len(inks) + 1))
            for i, ink in enumerate(inks):
                c.polygon([(u + wide * cut[i], y), (u + wide * cut[i + 1], y), (u + wide * cut[i + 1], y + 1.1), (u + wide * cut[i], y + 1.1)], fill=ink, color=ink, width=0.1)
            c.path([(u, y), (u + wide, y), (u + wide, y + 1.1), (u, y + 1.1)], color="#6B7280", width=0.7, closed=True)
        c.arrow((m - 0.12, y + 0.55), (m + 0.14, y + 0.55), color="ink", width=1.0)
        for j, t in enumerate(does):
            c.text((m, 3.3 - 0.5 * j), STRUT + t)
        for j, t in enumerate(helps):
            c.text((m, 1.25 - 0.5 * j), STRUT + t, color=RIGHT)

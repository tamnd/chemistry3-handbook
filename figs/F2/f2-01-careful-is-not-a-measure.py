"""F2, Chapter 1, fig:rsk-careful. Five entries for the field "minimize it", and when each of them needs a person to think of it."""

from _f2_01 import CALM, HOT, STEEL, tint, words

from chb.figlib import FULL, figure

SAY = ["``Be careful.''", "``Wear glasses.''", "``Put it at the back.''", "``Use half as much.''", "``Use something else.''"]


@figure("f2-01-careful-is-not-a-measure", size=(FULL, 1.95), kind="graph",
        alt="Five rows against five days. Be careful: a black bar through the whole task on each day. Wear glasses: three marks on each day, and one of them, on the fourth day, is "
            "forgotten. Put it at the back: one mark on each day. Use half as much, and use something else: one mark before the first day, and none later.")
def careful(c):
    c.view(0, 13.4, 0, 4.95)
    x0, w, day = 4.35, 1.5, 1.8
    words(c, 3.62, 4.65, "before", color=STEEL)
    for i in range(5):
        x = x0 + day * i
        c.polygon([(x, 0.1), (x + w, 0.1), (x + w, 4.35), (x, 4.35)], fill=tint(STEEL, 0.86), color=None)
        words(c, x + w / 2, 4.65, f"day {i + 1}", color=STEEL)
    marks = 0
    for k, name in enumerate(SAY):
        y = 3.92 - 0.85 * k
        words(c, 0.05, y, name, pos="right", color=HOT if k == 0 else CALM if k > 2 else "ink")
        c.segment((3.2, y - 0.425), (x0 + 4 * day + w, y - 0.425), color="light", width=0.4)
        for i in range(5):
            x = x0 + day * i
            if k == 0:
                c.polygon([(x, y - 0.15), (x + w, y - 0.15), (x + w, y + 0.15), (x, y + 0.15)], fill="ink", color=None)
            for u in {1: (0.06, 0.55, 1.1), 2: (0.06,)}.get(k, ()):
                q = (x + u + 0.07, y)
                if k == 1 and (i, u) == (3, 1.1):
                    c.circle(q, 0.14, color=HOT, width=1.2, fill="white")
                    words(c, q[0] + 0.02, y - 0.3, "forgotten", color=HOT, size="footnotesize")
                else:
                    c.circle(q, 0.11, fill="ink", color=None)
                    marks += 1
        if k > 2:
            c.circle((3.62, y), 0.11, fill="ink", color=None)
    assert marks == 14 + 5

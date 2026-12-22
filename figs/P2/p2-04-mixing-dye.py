"""P2, Chapter 4, fig:why-mixing-dye. A drop of dye in a glass, and ten dye molecules that walk among 200 places."""

import random

from _p2_04 import DYE, WATER

from chb.figlib import BACK, FULL, figure, tint

COLS, ROWS, DROP = 10, 20, 10
STEPS = (0, 60, 3000)                                  # steps for each molecule


def walk(seed=11):
    """The places of the dye molecules after the given numbers of steps. They start in five by two places near the top."""
    rnd = random.Random(seed)
    at = [(x, y) for y in (16, 17) for x in range(2, 7)]
    assert len(at) == DROP
    out, done = [], 0
    for n in STEPS:
        for _ in range((n - done) * DROP):
            i = rnd.randrange(DROP)
            dx, dy = rnd.choice(((1, 0), (-1, 0), (0, 1), (0, -1)))
            p = (at[i][0] + dx, at[i][1] + dy)
            if 0 <= p[0] < COLS and 0 <= p[1] < ROWS and p not in at:
                at[i] = p
        done = n
        out.append(list(at))
    return out


def glass(c, x, y, stage):
    """A glass of water with the dye together, in a cloud, or everywhere."""
    w, h = 2.0, 3.2
    c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, color=None, layer=BACK,
           fill=tint(DYE, 0.62) if stage == 2 else tint(WATER, 0.86))
    if stage == 1:
        for r, t in ((0.92, 0.74), (0.66, 0.58), (0.4, 0.4)):
            c.circle((x + w / 2, y + 2.15), r, color=None, fill=tint(DYE, t))
    if stage == 0:
        c.circle((x + w / 2, y + 2.6), 0.22, color=DYE, fill=DYE)
    c.segment((x, y + h), (x + w, y + h), color="muted", width=0.6)
    c.path([(x, y + h + 0.4), (x, y), (x + w, y), (x + w, y + h + 0.4)], width=1.0)


@figure("p2-04-mixing-dye", size=(FULL, 2.5), kind="particles",
        alt="Three moments. At the start a dark drop in a glass of clear water, and ten dye molecules side by side in a "
            "grid of 200 places. Later a cloud, and the ten have moved apart. At the end evenly coloured water, and the "
            "ten are spread over the whole grid.")
def mixing_dye(c):
    a = 0.2
    for k, at in enumerate(walk()):
        x = k * 5.6
        glass(c, x, 0.2, k)
        gx, gy = x + 2.6, 0.0
        for i in range(COLS):
            for j in range(ROWS):
                dye = (i, j) in at
                c.circle((gx + a * (i + 0.5), gy + a * (j + 0.5)), 0.085 if dye else 0.055, color=None,
                         fill=DYE if dye else tint(WATER, 0.6))
        c.path([(gx, gy), (gx + a * COLS, gy), (gx + a * COLS, gy + a * ROWS), (gx, gy + a * ROWS)], closed=True, width=0.7)
        c.text((x + 2.3, 4.45), ("at the start", "after 60 steps each", "after 3000 steps each")[k], pos="center", color="muted")

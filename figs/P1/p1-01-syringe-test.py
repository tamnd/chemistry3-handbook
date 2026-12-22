"""P1, Chapter 1, fig:ato-syringe-test. A closed syringe with air and one with water, before and after a push."""

import random

from _p1_01 import GRAIN, MARK

from chb.figlib import FULL, figure, tint

L, H, N = 3.6, 1.3, 14


def syringe(c, x, y, left):
    """The barrel with a cap at the right end; the gas or the water fills the length `left` in front of the piston."""
    c.path([(x, y + H), (x + L, y + H), (x + L, y + 0.8 * H)], width=1.1)
    c.path([(x, y), (x + L, y), (x + L, y + 0.2 * H)], width=1.1)
    c.path([(x + L, y + 0.8 * H), (x + L + 0.35, y + 0.8 * H), (x + L + 0.35, y + 0.2 * H), (x + L, y + 0.2 * H)], width=1.1)
    c.path([(x + L + 0.35, y + 0.1 * H), (x + L + 0.6, y + 0.1 * H), (x + L + 0.6, y + 0.9 * H), (x + L + 0.35, y + 0.9 * H)],
           closed=True, fill="muted", width=0.8)
    p = x + L - left
    c.path([(p - 0.25, y + 0.05), (p, y + 0.05), (p, y + H - 0.05), (p - 0.25, y + H - 0.05)], closed=True, fill="ink")
    c.segment((p - 1.0, y + H / 2), (p - 0.25, y + H / 2), width=2.4)
    c.segment((p - 1.0, y + 0.25 * H), (p - 1.0, y + 0.75 * H), width=2.4)
    return p


def crowd(c, x, y, left, seed):
    rnd, at = random.Random(seed), []
    while len(at) < N:
        q = (x + L - left + 0.17 + (left - 0.34) * rnd.random(), y + 0.17 + (H - 0.34) * rnd.random())
        if all((q[0] - r[0]) ** 2 + (q[1] - r[1]) ** 2 > 0.07 for r in at):
            at.append(q)
            c.circle(q, 0.1, fill=MARK, color=None)


def liquid(c, x, y, left):
    d = 0.216
    for j in range(6):
        k = 0
        while (k + 1 + 0.5 * (j % 2)) * d <= left - 0.02:
            c.circle((x + L - left + (k + 0.5 + 0.5 * (j % 2)) * d, y + 0.13 + j * 0.206), 0.1, fill=tint(MARK, 0.35), color=None)
            k += 1


@figure("p1-01-syringe-test", size=(FULL, 2.8), kind="particles",
        alt="Four closed syringes. Above, air: fourteen dots far apart fill the barrel, and after a push the same fourteen "
            "dots are in half the length. Below, water: the dots touch each other, and after the same push the piston is "
            "where it was.")
def syringe_test(c):
    for y, words, left in ((2.6, "air", L / 2), (0.0, "water", L)):
        c.text((-1.3, y + H / 2), words, pos="left")
        for x, room in ((0.0, L), (7.4, left)):
            p = syringe(c, x, y, room)
            if words == "air":
                crowd(c, x, y, room, 3 if x else 8)
            else:
                liquid(c, x, y, room)
            if x:
                c.arrow((p - 2.0, y + H / 2), (p - 1.12, y + H / 2), color=GRAIN, width=2.2)
    c.text((L / 2, 4.35), "before")
    c.text((7.4 + L / 2, 4.35), "after a push")

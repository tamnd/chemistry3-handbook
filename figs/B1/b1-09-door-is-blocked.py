"""B1, Chapter 9, fig:inh-door. An idea of the channel of cyclooxygenase: the chain slides in, or the acetyl group is in the way."""

import math

from _b1 import PROTEIN, page, tint
from _b1_08 import say
from _b1_09 import BRAKE, SUBSTRATE
from chb.figlib import FULL, figure

STEP, HIGH, SERINE = 0.25, 3.0, 3.75                      # cm for one carbon of the chain, the middle of the channel, the place of the serine


def chain(c, x, tip, n=20):
    """Twenty carbons as a zigzag with the head at `tip` in the channel; outside, the chain bends up."""
    turn, r = 1.05, 0.55
    p = []
    for k in range(n):
        s = tip - STEP * k
        if s >= turn:
            q, u = (s, HIGH), (0.0, 1.0)
        elif turn - s <= r * math.pi / 2:
            a = (turn - s) / r
            q, u = (turn - r * math.sin(a), HIGH + r - r * math.cos(a)), (math.sin(a), math.cos(a))
        else:
            q, u = (turn - r, HIGH + r + (turn - s) - r * math.pi / 2), (1.0, 0.0)
        z = 0.11 if k % 2 else -0.11
        p.append((x + q[0] + z * u[0], q[1] + z * u[1]))
    c.path(p, color=SUBSTRATE, width=2.2)
    assert len(p) == 20


@figure("b1-09-door-is-blocked", size=(FULL, 2.6), kind="drawing",
        alt="Two cuts through a protein with a narrow channel that ends in a round room. Left, a zigzag chain passes a serine on the wall and its end is in the room. Right, the serine carries an orange acetyl group that fills the channel, and the chain stops in front of it.")
def draw(c):
    page(c, FULL, 2.6)
    for k in range(2):
        x = 0.1 + 6.75 * k
        c.rounded_rect(x + 1.35, 1.2, x + 6.45, 4.85, 0.35, fill=tint(PROTEIN, 0.62), color=PROTEIN, width=0.9)
        room, r, half = (x + 5.3, HIGH), 0.8, 0.42
        a = math.asin(half / r)
        arc = [(room[0] - r * math.cos(t), room[1] + r * math.sin(t)) for t in [a + (2 * math.pi - 2 * a) * i / 50 for i in range(51)]]
        c.polygon([(x + 1.33, HIGH + half), *arc, (x + 1.33, HIGH - half)], fill="white", color=None)
        c.path([(x + 1.35, HIGH + half), *arc, (x + 1.35, HIGH - half)], color=PROTEIN, width=0.9)
        s = x + SERINE
        c.segment((s, HIGH - half - 0.3), (s, HIGH - half + 0.02), color="#374151", width=2.4)
        c.circle((s, HIGH - half + 0.08), 0.12, n=28, fill="#C81E1E", color="white", width=0.6)
        if k:
            for q, w in (((s, HIGH - 0.06), 0.19), ((s - 0.12, HIGH + 0.24), 0.17), ((s + 0.24, HIGH + 0.12), 0.14)):
                c.circle(q, w, n=36, fill=BRAKE if w > 0.15 else "#C81E1E", color="white", width=0.6)
        chain(c, x, 5.35 if k == 0 else 3.2)
        say(c, (s, HIGH - half - 0.55), "serine 530", "center")
        say(c, (x + 5.3, HIGH + 1.2), "place of work", "center", PROTEIN)
        if k:
            say(c, (s, HIGH + 0.8), "acetyl group", "center", BRAKE)
        say(c, (x + 3.9, 0.7), ("the chain slides in", "the chain stops at the door")[k], "center", "mutedtext")
        say(c, (x + 1.5, 5.35), "chain of 20 carbons", "right", SUBSTRATE, gap=0)

"""P1, Chapter 14, fig:sti-heat-shakes-the-order. Dipoles in a cold and in a warm box, and the energy that is left."""

import math
import random

from _p1_14 import COLD, HCL, HOT, PULL, R, mean_pair

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import physics as ph

NX, NY, STEP = 5, 4, 2.0


def energy(turn, i, a):
    """The energy of dipole i at the angle a (degrees) with all the others, in kJ/mol. The nearest are 400 pm away."""
    x, y = i % NX, i // NX
    e, a = 0.0, math.radians(a)
    for j, b in enumerate(turn):
        if j != i:
            dx, dy, b = j % NX - x, j // NX - y, math.radians(b)
            r = math.hypot(dx, dy)
            e += HCL / r ** 3 * (math.cos(a - b) - 3 * (dx * math.cos(a) + dy * math.sin(a)) * (dx * math.cos(b) + dy * math.sin(b)) / r ** 2)
    return e


def shaken(t, seed, rounds=1500):
    """The directions at t kelvin after many trials (Metropolis), and the mean energy of one dipole over the second half."""
    rnd = random.Random(seed)
    turn, mean = [360 * rnd.random() for _ in range(NX * NY)], []
    for k in range(rounds):
        for i in range(NX * NY):
            new = 360 * rnd.random() if k % 2 else turn[i] + rnd.gauss(0, 25)
            de = energy(turn, i, new) - energy(turn, i, turn[i])
            if de <= 0 or rnd.random() < math.exp(-de / (R * t)):
                turn[i] = new % 360
        if k > rounds / 2 and k % 10 == 0:
            mean.append(sum(energy(turn, i, turn[i]) for i in range(NX * NY)) / (2 * NX * NY))
    return turn, sum(mean) / len(mean)


@figure("p1-14-heat-shakes-the-order", size=(FULL, 2.3), panels=3, ratios=(1, 1, 1.15), share=False, kind="particles",
        alt="Two boxes with twenty molecules of hydrogen chloride each, simulated. At 30 kelvin the molecules point along "
            "rows, heads behind tails. At 300 kelvin they point in all directions. Beside them a graph: the mean energy of two "
            "molecules rises from minus 2.2 kilojoules per mole at zero kelvin to minus 0.3 at 300 kelvin.")
def heat_shakes(cold, warm, graph):
    means = []
    for c, t, seed, words in ((cold, 30, 4, "30 K, simulated"), (warm, 300, 4, "300 K, simulated")):
        turn, e = shaken(t, seed)
        means.append(e)
        ch.box(c, -STEP * 0.62, -STEP * 0.62, (NX - 0.38) * STEP, (NY - 0.38) * STEP)
        for i, a in enumerate(turn):
            ch.molecule(c, (i % NX * STEP, i // NX * STEP), "HCl", r=0.55, turn=a, show="none")
        c.caption = words
    assert means[0] < 2.5 * means[1] < 0
    f = ph.Frame(graph, (0, 420), (-2.6, 0.0), box=(0, 0, 10, 7.4))
    f.axes("T", "E", "K", "kJ/mol", xticks=(100, 200, 300, 400), yticks=(-2, -1), grid=False)
    graph.path([f(0, -2 * HCL), f(400, -2 * HCL)], color="muted", width=0.9, dash="dashed")
    ts = [2, 5, 10, 15, 20, 30, 40, 50, 60, 80, 100, 130, 160, 200, 250, 300, 350, 400]
    f.curve((ts, [mean_pair(HCL, t) for t in ts]), color=PULL)
    for t, colour in ((30, COLD), (300, HOT)):
        f.point(t, mean_pair(HCL, t), color=colour)
    graph.caption = "what the dipoles are worth"

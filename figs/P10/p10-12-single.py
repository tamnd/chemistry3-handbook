"""P10, Chapter 12, section 2 and the opening: eight clicks, three views, many tries, a chance in place of a share, the short list, one or many."""

import random
from itertools import pairwise

from _p10_12 import (
    BACK,
    COLD,
    EVENTS,
    FILL,
    FLEROVIUM,
    FULL,
    GOLD,
    GREY,
    ICE,
    INK,
    MARK,
    PALE,
    WRONG,
    Plot,
    bold,
    card,
    cross,
    figure,
    lines,
    np,
    numbers,
    page,
    rect,
    sign,
    step,
    tick,
    tint,
    words,
)


def gold_wall(c, x0, x1, y, r=0.2, up=False, rows_=2):
    """A wall of gold atoms from x0 to x1 whose surface is at the height y. up: the wall lies above y."""
    n = round((x1 - x0) / (2 * r))
    s = (x1 - x0) / (2 * n)
    for j in range(rows_):
        for k in range(n - j % 2):
            v = r * (1 + 1.73 * j)
            c.circle((x0 + s * (2 * k + 1 + j % 2), y + (v if up else -v)), r, fill=tint(GOLD, 0.15), color="#A16207", width=0.7, layer=FILL)


@figure("p10-12-opening-eight-clicks", size=(FULL, 2.1), aspect="auto", kind="story",
        alt="Three long bars for three runs. On the first two marks, on the second one mark, on the third five marks. Nothing else is on the bars.")
def opening(c):
    """fig:edg-opening."""
    page(c, 2.1)
    dice = random.Random(114)
    for k, run in enumerate(("I", "II", "III")):
        y = 4.2 - 1.5 * k
        mine = [e for e in EVENTS if e["run"] == run]
        assert len(mine) == (2, 1, 5)[k]
        words(c, 0.1, y, bold(("first run", "second run", "third run")[k]), "right")
        rect(c, 2.4, y - 0.3, 11.3, y + 0.3, "#F1F2F4", GREY, 0.8, BACK)
        at = sorted(dice.uniform(0.04, 0.96) for _ in mine)
        while len(at) > 1 and min(b - a for a, b in pairwise(at)) < 0.07:
            at = sorted(dice.uniform(0.04, 0.96) for _ in mine)
        for a in at:
            c.segment((2.4 + 8.9 * a, y - 0.3), (2.4 + 8.9 * a, y + 0.3), color=FLEROVIUM, width=1.0)
            sign(c, "flerovium", 2.4 + 8.9 * a, y, 0.17)
        words(c, 11.6, y, f"{len(mine)} atom" + ("s" if len(mine) > 1 else ""), "right", color=FLEROVIUM)
    words(c, 6.85, 0.3, "time goes to the right; the distances are ours", color=GREY)


@figure("p10-12-three-views-an-atom-on-gold", size=(FULL, 2.7), aspect="auto", kind="three-views",
        alt="Three panels. Left, a flat channel with a gold wall, warm at one end and cold at the other, and an arrow for the gas. Middle, one atom of flerovium sits on a layer of gold atoms. "
            "Right, bars for the chance to find the atom in each part of the channel, high at the start and low further on, with a small hill at the cold end.")
def views(c):
    """fig:edg-three-views."""
    page(c, 2.7)
    for k, name in enumerate(("what you see", "what the atom does", "what the symbols say")):
        x = 0.1 + 4.5 * k
        card(c, x, 0.15, x + 4.3, 6.75, GREY, 0.97)
        words(c, x + 2.15, 6.35, bold(name))
    # the channel
    for y in (4.75, 3.35):
        for j in range(12):
            u = 0.4 + 0.31 * j
            rect(c, u, y, u + 0.31, y + 0.28, tint(GOLD, 0.2) if j < 6 else tint(ICE, 0.1 * (11 - j)), "#A16207" if j < 6 else COLD, 0.5)
    step(c, (0.7, 4.17), (3.8, 4.17), color=GREY)
    words(c, 2.2, 4.45, "gas", color=GREY, size="footnotesize")
    words(c, 0.4, 5.4, "warm", "right", color="#A16207")
    words(c, 4.1, 5.4, "cold", "left", color=COLD)
    lines(c, 2.25, 2.35, ["a flat channel", "lined with gold.", "The atom: nothing", "to see"])
    # the atom
    gold_wall(c, 4.95, 8.55, 3.75, 0.2)
    c.circle((6.75, 4.02), 0.27, fill=tint(FLEROVIUM, 0.3), color=FLEROVIUM, width=1.4, layer=MARK)
    c.path([(5.2, 5.6), (6.1, 4.5), (6.5, 4.25)], color=FLEROVIUM, width=1.1, dash="dashed")
    c.path([(7.05, 4.3), (7.6, 4.85), (8.25, 5.6)], color=FLEROVIUM, width=1.1, dash="dashed", arrow="->")
    lines(c, 6.75, 2.35, ["it touches, sits,", "leaves, touches", "again, and decays", "somewhere"])
    # the chance
    high = (1.0, 0.8, 0.62, 0.48, 0.36, 0.27, 0.05, 0.05, 0.08, 0.3, 0.5, 0.12)
    for j, h in enumerate(high):
        u = 9.45 + 0.31 * j
        rect(c, u, 3.35, u + 0.27, 3.35 + 2.0 * h, tint(FLEROVIUM, 0.45), FLEROVIUM, 0.7)
    c.segment((9.35, 3.35), (13.2, 3.35), color=INK, width=1.0)
    words(c, 11.4, 5.7, "chance", color=GREY)
    lines(c, 11.25, 2.35, ["for each part of the", "channel a chance to", "find the atom there", "(a sketch)"])


def tries(n, seed=6):
    """The model of the moving figure in still form: for each touch the time on the wall and the time in the gas after it, in units of the mean time in the gas."""
    dice = random.Random(seed)
    return [(dice.expovariate(1 / 3.0), dice.expovariate(1.0)) for _ in range(n)]


@figure("p10-12-one-atom-many-tries", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="Above, a line of time for the first twelve touches: filled pieces for the time on the wall and gaps for the time in the gas, both of all lengths. "
            "Below, the share of the time that the atom has spent on the wall, against the number of touches from 1 to 1000. It jumps at the start and settles near 0.75.")
def many(c):
    """fig:edg-many-tries. The moving form is interactive/one-atom-many-tries."""
    page(c, 3.2)
    way = tries(1000)
    words(c, 0.1, 7.75, "The first twelve touches. Teal: on the wall. White: in the gas.", "right")
    x, scale = 0.2, 12.9 / sum(a + b for a, b in way[:12])
    rect(c, 0.2, 6.75, 13.1, 7.3, "white", GREY, 0.8, BACK)
    for a, b in way[:12]:
        rect(c, x, 6.75, x + a * scale, 7.3, tint(FLEROVIUM, 0.35), FLEROVIUM, 0.6)
        x += (a + b) * scale
    f = Plot(c, (1.5, 1.1, 12.9, 5.6), (1, 1000), (0.4, 1), (True, False))
    f.axes([(1, "1"), (10, "10"), (100, "100"), (1000, "1000")], numbers((0.4, 0.6, 0.8, 1.0)), "touches so far", "share of the time on the wall (model, invented numbers)")
    on = np.cumsum([a for a, _ in way])
    share = on / (on + np.cumsum([b for _, b in way]))
    f.curve(range(1, 1001), share, FLEROVIUM, 1.8)
    f.curve([1, 1000], [0.75, 0.75], WRONG, 1.1, "dashed")
    f.text(1000, 0.75, "what the hold decides", "left", dy=-0.45, color=WRONG)
    assert abs(share[-1] - 0.75) < 0.02 and max(abs(share[:10] - 0.75)) > 0.08 and share.min() > 0.4


@figure("p10-12-chance-in-place-of-share", size=(FULL, 2.9), aspect="auto", kind="particles",
        alt="Left, a glass with two layers and 100 dots, 80 in the upper layer and 20 in the lower one. Right, ten rows of ten small glasses, each a look at the same single molecule: in 80 the dot is above, in 20 it is below.")
def share(c):
    """fig:edg-chance-share."""
    page(c, 2.9)
    dice = random.Random(8)
    words(c, 2.8, 7.0, bold("100 molecules, one look"))
    words(c, 9.9, 7.0, bold("one molecule, 100 looks"))
    rect(c, 0.6, 3.7, 5.0, 6.3, "#FEF3C7", None, layer=BACK)
    rect(c, 0.6, 1.1, 5.0, 3.7, "#DBEAFE", None, layer=BACK)
    c.path([(0.6, 6.6), (0.6, 1.1), (5.0, 1.1), (5.0, 6.6)], color=INK, width=1.3)
    c.segment((0.6, 3.7), (5.0, 3.7), color=GREY, width=0.8)
    for n, low, high in ((80, 3.85, 6.15), (20, 1.25, 3.55)):
        at = []
        while len(at) < n:
            p = (dice.uniform(0.75, 4.85), dice.uniform(low, high))
            if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 0.05 for q in at):
                at.append(p)
        for p in at:
            c.circle(p, 0.075, fill=FLEROVIUM, color=None, layer=MARK)
    words(c, 2.8, 0.55, "80 above, 20 below")
    looks = [True] * 80 + [False] * 20
    dice.shuffle(looks)
    for k, up in enumerate(looks):
        x, y = 6.75 + 0.63 * (k % 10), 6.0 - 0.52 * (k // 10)
        rect(c, x, y, x + 0.42, y + 0.21, "#FEF3C7", None, layer=BACK)
        rect(c, x, y - 0.21, x + 0.42, y, "#DBEAFE", None, layer=BACK)
        c.path([(x, y + 0.21), (x, y - 0.21), (x + 0.42, y - 0.21), (x + 0.42, y + 0.21)], color=GREY, width=0.6)
        c.circle((x + 0.21, y + (0.1 if up else -0.1)), 0.07, fill=FLEROVIUM, color=None, layer=MARK)
    words(c, 9.9, 0.55, "80 times above, 20 times below")
    assert sum(looks) == 80


@figure("p10-12-short-life-short-list", size=(FULL, 2.3), aspect="auto", kind="story",
        alt="Two columns. Left, questions that one atom can answer: where does it stick, which liquid does it choose, how heavy is its molecule. Right, questions that need a piece: at which temperature does it melt, which colour has it, how do its atoms lie in a crystal.")
def short(c):
    """fig:edg-short-list."""
    page(c, 2.3)
    for x, name, color, asks, can in ((0.1, "One atom can answer", FLEROVIUM, ("Where does it stick?", "Which liquid does it choose?", "How heavy is its molecule?"), True),
                                      (6.85, "This needs a piece", WRONG, ("At what temperature does it melt?", "What colour has it?", "How do its atoms lie in a crystal?"), False)):
        card(c, x, 0.15, x + 6.5, 5.7, color, 0.95)
        words(c, x + 3.25, 5.2, bold(name), color=color)
        for k, ask in enumerate(asks):
            y = 4.2 - 1.35 * k
            card(c, x + 0.25, y - 0.5, x + 6.25, y + 0.5, PALE, fill="white")
            (tick if can else cross)(c, x + 0.7, y)
            words(c, x + 1.15, y, ask, "right")


@figure("p10-12-check-one-or-many", size=(FULL, 1.3), aspect="auto", kind="story",
        alt="Six cards with words: boiling point, hold on gold, colour of the metal, mass, density, chance to be in the upper liquid.")
def check(c):
    """fig:edg-check-one."""
    page(c, 1.3)
    for k, name in enumerate((["boiling point"], ["hold on gold"], ["colour", "of the metal"], ["mass"], ["density"], ["chance to be in", "the upper liquid"])):
        x, y = 0.1 + 4.5 * (k % 3), 1.75 - 1.6 * (k // 3)
        card(c, x, y, x + 4.25, y + 1.4, GREY, 0.95)
        lines(c, x + 2.12, y + 0.7 + 0.22 * (len(name) - 1), name)

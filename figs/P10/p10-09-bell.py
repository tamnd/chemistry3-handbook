"""P10, Chapter 9, the opening and Page 9.1: which lead, the three views, a flock with a few marks, the mark in the root of a bean."""

import random

from _p10_fol import BACK, BELL, FILL, FULL, GREEN, GREY, INK, MARK, PALE, WATER, Plot, atom, card, figure, glass, leaf, np, page, tint, way, words


def plant(c, x, marked):
    """A bean in a glass, with its lead atoms. `marked` holds the numbers of the marked ones."""
    glass(c, x - 1.45, 0.5, x + 1.45, 3.1, 2.75)
    for dx in (-0.75, -0.3, 0.2, 0.7):
        c.path([(x, 3.0), (x + 0.3 * dx, 2.2), (x + dx, 1.5), (x + 1.15 * dx, 1.0)], color="#A16207", width=1.2, layer=FILL, smooth=True)
    c.path([(x, 3.0), (x + 0.06, 4.3), (x, 5.9)], color=GREEN, width=2.4, layer=FILL, smooth=True)
    leaf(c, x + 0.03, 4.0, 2.3, 0.62, 28)
    leaf(c, x + 0.03, 4.7, 2.3, 0.62, 152)
    leaf(c, x, 5.85, 1.0, 0.32, 80)
    spots = [(-1.15, 2.3), (-0.95, 0.85), (-0.45, 2.45), (0.45, 2.4), (1.15, 2.1), (1.1, 0.85), (-1.15, 1.45), (0.35, 0.8), (1.0, 1.4),   # in the water
             (0.8, 4.45), (1.45, 4.72), (1.2, 4.98), (-0.75, 5.0), (-1.4, 5.42), (-1.25, 5.1), (0.05, 6.3)]                                   # in the leaves
    for k, (dx, y) in enumerate(spots):
        atom(c, x + dx, y, 0.1, marked=k in marked)


@figure("p10-09-opening-which-lead", size=(FULL, 2.95), aspect="auto", kind="drawing", alt="The same bean plant in a glass of water twice. On the left all sixteen lead atoms in the water and in the leaves look alike. On the right some atoms in the water and some in the leaves are marked with a blue ring.")
def opening(c):
    """P10, Chapter 9, fig:fol-opening."""
    page(c, FULL, 2.95)
    plant(c, 3.3, ())
    plant(c, 10.1, (0, 4, 7, 10, 13))
    words(c, 3.3, 7.15, "Where was this lead before?")
    words(c, 10.1, 7.15, "These atoms were in the glass.")
    words(c, 6.7, 3.6, "a lead", color=GREY)
    words(c, 6.7, 3.18, "atom", color=GREY)
    atom(c, 6.7, 4.1, 0.13)
    words(c, 6.7, 1.95, "a marked", color=BELL)
    words(c, 6.7, 1.53, "one", color=BELL)
    atom(c, 6.7, 2.5, 0.13, marked=True)


@figure("p10-09-three-views-a-tracer", size=(FULL, 1.95), aspect="auto", kind="three-views", alt="Three panels. First, a photographic film with the dark print of a leaf, darkest along the veins. Second, a molecule of six atoms in a chain, one of them marked. Third, a graph with nine open points for the counts, which rise and then level off.")
def three_views(c):
    """P10, Chapter 9, fig:fol-three-views."""
    page(c, FULL, 1.95)
    card(c, 0.2, 0.7, 4.1, 4.1, fill="#EEF0F2")
    leaf(c, 0.6, 1.15, 4.0, 0.95, 40, color="#9CA3AF", fill="#C9CDD3", vein=False)
    a = np.array([np.cos(np.radians(40)), np.sin(np.radians(40))])
    b = np.array([-a[1], a[0]])
    foot = np.array([0.6, 1.15])
    c.segment(tuple(foot), tuple(foot + 3.75 * a), color=INK, width=2.4, layer=MARK)
    for u, long in ((0.8, 0.62), (1.4, 0.75), (2.0, 0.72), (2.6, 0.55)):
        for s in (1, -1):
            c.segment(tuple(foot + u * a), tuple(foot + (u + 0.5) * a + s * long * b), color="#374151", width=1.4, layer=MARK)
    words(c, 2.15, 0.3, "what you see")

    at = [(5.05 + 0.68 * k, 2.35 + (0.32 if k % 2 else -0.32)) for k in range(6)]
    c.path(at, color=INK, width=1.6, layer=FILL)
    for k, (x, y) in enumerate(at):
        atom(c, x, y, 0.2, marked=k == 1)
    words(c, 6.75, 0.3, "what the atoms do")

    p = Plot(c, (9.95, 1.15, 13.2, 3.6), (0, 10), (0, 1.1))
    p.axes(ylabel="counts per minute")
    words(c, 13.2, 0.85, "time", pos="left")
    t = np.arange(0.6, 10, 1.1)
    shake = np.array([0.02, -0.03, 0.03, -0.01, 0.035, -0.03, 0.01, 0.03, -0.02])
    p.dots(t, 1 - np.exp(-t / 3.2) + shake, r=1.9, color=BELL, hollow=True)
    words(c, 11.5, 0.3, "what you count")


def flock(run, atoms=60, stay=0.82, steps=12):
    """The step in which each atom goes into the leaf. The same rule as in the moving figure: a simple generator with 2^31 - 1."""
    s, out = run * 7919 + 17, []
    for _ in range(atoms):
        when = steps + 1
        for k in range(1, steps + 1):
            s = s * 48271 % 2147483647
            if s / 2147483647 > stay:
                when = min(when, k)
        out.append(when)
    return out


@figure("p10-09-one-with-a-bell", size=(FULL, 2.55), aspect="auto", kind="drawing", alt="A flock of sixty atoms, six of them marked. After three steps a part has gone from the water on the left into the leaf on the right. Two bars below compare the share of all atoms that has arrived with the share of the marked atoms.")
def bell(c):
    """P10, Chapter 9, fig:fol-one-with-a-bell."""
    page(c, FULL, 2.55)
    c.rounded_rect(0.3, 2.2, 6.2, 5.9, 0.15, color=WATER, fill=tint(WATER, 0.88), width=1.1, layer=BACK)
    c.rounded_rect(7.2, 2.2, 13.1, 5.9, 0.6, color=GREEN, fill=tint(GREEN, 0.88), width=1.1, layer=BACK)
    words(c, 3.25, 6.2, "water")
    words(c, 10.15, 6.2, "leaf")
    way(c, (6.3, 4.05), (7.1, 4.05), color=GREY)
    when, step = flock(2), 3
    rng = random.Random(4)
    cells = [(j, i) for j in range(10) for i in range(6)]
    rng.shuffle(cells)
    for k, (j, i) in enumerate(cells):
        x = 0.72 + 0.56 * j + (6.9 if when[k] <= step else 0)
        atom(c, x, 2.55 + 0.6 * i, 0.105, marked=k < 6)
    whole, some = sum(w <= step for w in when), sum(w <= step for w in when[:6])
    for y, n, of, s, col in ((1.35, whole, 60, "all atoms", GREY), (0.65, some, 6, "marked ones", BELL)):
        words(c, 0.3, y, s, pos="right")
        c.polygon([(2.6, y - 0.16), (10.6, y - 0.16), (10.6, y + 0.16), (2.6, y + 0.16)], fill="white", color=PALE, width=0.8, layer=FILL)
        c.polygon([(2.6, y - 0.16), (2.6 + 8 * n / of, y - 0.16), (2.6 + 8 * n / of, y + 0.16), (2.6, y + 0.16)], fill=col, color=None, layer=MARK)
        words(c, 10.8, y, f"{n} of {of} arrived", pos="right")


@figure("p10-09-lead-up-and-down", size=(FULL, 2.35), aspect="auto", kind="graph", alt="A sketch without numbers. While the water has marked lead, the mark in the root rises. After the change to unmarked lead the mark falls to a low rest. A broken line for the amount of lead in the root stays level.")
def up_down(c):
    """P10, Chapter 9, fig:fol-lead-up-and-down."""
    page(c, FULL, 2.35)
    p = Plot(c, (0.6, 0.75, 10.0, 5.0), (0, 10), (0, 1.2))
    p.room(0, 4, BELL, 0.9)
    p.axes()
    words(c, 10.0, 0.4, "time", pos="left")
    words(c, 0.5, 5.5, "in the root")
    t = np.linspace(0, 4, 120)
    p.points(t, 1 - np.exp(-t / 1.1), color=BELL, width=2.0)
    p.points(t, 1.035 * (1 - np.exp(-t / 1.05)), color=INK, width=1.2, dash="dashed")
    top = 1 - np.exp(-4 / 1.1)
    t = np.linspace(4, 10, 160)
    p.points(t, 0.14 + (top - 0.14) * np.exp(-(t - 4) / 1.3), color=BELL, width=2.0)
    p.points([4, 10], [1.035 * (1 - np.exp(-4 / 1.05))] * 2, color=INK, width=1.2, dash="dashed")
    p.text(2.3, 0.2, "marked lead")
    p.text(2.3, 0.08, "in the water")
    p.text(7.4, 0.66, "much unmarked lead")
    p.text(7.4, 0.54, "in the water")
    words(c, 10.15, p.at(0, 1.02)[1], "amount of lead", pos="right")
    words(c, 10.15, p.at(0, 0.15)[1], "marked lead", pos="right", color=BELL)

"""P10, Chapter 9, Pages 9.5 and 9.6, a problem and the summary: slow heavy bonds, owl and lamp, four jobs, click or weigh, two pools, the chapter in a row."""

import math

from _p10_fol import BACK, BELL, FILL, FULL, GREEN, GREY, INK, MARK, PALE, SILENT, WARM, WATER, Plot, atom, figure, flag, marks, np, page, tint, wavy, way, words


@figure("p10-09-heavier-is-slower", size=(FULL, 1.95), aspect="auto", kind="graph", alt="Four bars. Bonds with the light atom: 100. With carbon-13: 95. With carbon-14: 92. With deuterium: 14.")
def heavier(c):
    """P10, Chapter 9, fig:fol-heavier."""
    page(c, FULL, 1.95)
    slow = [math.exp(1000 * (1 - math.sqrt(6.0 / (12 * m / (12 + m)))) / (2 * 207.2)) for m in (13, 14)]
    rows = (("the light atom", 100.0, GREY), ("carbon-13", 100 / slow[0], BELL), ("carbon-14", 100 / slow[1], BELL), ("deuterium", 100 / 6.9, SILENT))
    for k, (name, v, col) in enumerate(rows):
        y = 3.75 - 0.85 * k
        words(c, 3.0, y, name, pos="left")
        c.polygon([(3.2, y - 0.24), (3.2 + 0.085 * v, y - 0.24), (3.2 + 0.085 * v, y + 0.24), (3.2, y + 0.24)], fill=col, color=None, layer=FILL)
        words(c, 3.35 + 0.085 * v, y, f"{v:.0f}", pos="right")
    c.segment((3.2, 0.75), (3.2, 4.15), color=INK, width=0.9)
    words(c, 3.2, 4.5, "bonds that break in the same time, in the worst usual case", pos="right", color=GREY)


def tree(c, x):
    c.polygon([(x - 0.22, 0.7), (x + 0.22, 0.7), (x + 0.14, 4.4), (x - 0.12, 4.4)], fill="#5B4636", color=None, layer=FILL)
    c.path([(x, 3.0), (x + 0.9, 3.35), (x + 1.7, 3.3)], color="#5B4636", width=4.0, layer=FILL, smooth=True)
    for u, v, r in ((-0.75, 4.7, 0.65), (0.05, 5.1, 0.72), (0.8, 4.75, 0.6)):
        c.circle((x + u, v), r, color=None, fill="#39533F", layer=FILL)


def owl(c, x, y, wide_eyes):
    c.polygon([(x + 0.33 * math.cos(a) * (1 + 0.1 * math.sin(a)), y + 0.5 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 50)], fill="#A9886A", color=INK, width=1.0, layer=MARK)
    for s in (-1, 1):
        c.polygon([(x + s * 0.28, y + 0.36), (x + s * 0.24, y + 0.68), (x + s * 0.08, y + 0.47)], fill="#A9886A", color=INK, width=0.8, layer=MARK)
        c.circle((x + s * 0.13, y + 0.2), 0.12, color=INK, fill="#FDE68A" if wide_eyes else "white", width=0.8, layer=MARK)
        if wide_eyes:
            c.circle((x + s * 0.13, y + 0.2), 0.05, color=None, fill=INK, layer=MARK)
        else:
            c.segment((x + s * 0.13 - 0.1, y + 0.2), (x + s * 0.13 + 0.1, y + 0.2), color=INK, width=1.2, layer=MARK)


@figure("p10-09-watcher-who-disturbs", size=(FULL, 2.7), aspect="auto", kind="story", alt="Two night scenes. Left: a small light far away, and the owl flies from its tree after a mouse. Right: a bright lamp stands at the tree, and the owl sits on the branch with its eyes shut.")
def watcher(c):
    """P10, Chapter 9, fig:fol-watcher."""
    page(c, FULL, 2.7)
    for x0 in (0.2, 6.9):
        c.rounded_rect(x0, 0.7, x0 + 6.35, 6.5, 0.12, color=None, fill="#DDE3EC", layer=BACK)
        c.segment((x0, 0.7), (x0 + 6.35, 0.7), color="#5B4636", width=2.0)
    tree(c, 1.6)
    c.circle((6.1, 1.35), 0.09, color="#D97706", fill="#FDE68A", width=0.8, layer=MARK)
    c.segment((6.1, 0.7), (6.1, 1.25), color=INK, width=1.0)
    x, y = 4.3, 3.5                                                     # the owl on the wing
    for s, up in ((-1, 0.62), (1, 0.45)):
        c.polygon([(x + s * 0.2, y + 0.25), (x + s * 0.8, y + up + 0.25), (x + s * 1.45, y + up - 0.1), (x + s * 0.95, y + 0.05), (x + s * 0.25, y - 0.15)], fill="#8F6F53", color=INK, width=1.0, layer=FILL)
    owl(c, x, y, True)
    c.polygon([(4.6 + 0.28 * math.cos(a), 0.92 + 0.16 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 40)], fill=GREY, color=INK, width=0.8, layer=MARK)
    c.path([(4.32, 0.9), (4.05, 0.82), (3.85, 0.95)], color=INK, width=1.0, smooth=True)
    way(c, (4.5, 2.7), (4.6, 1.4), color=GREY, dash="dashed")
    tree(c, 8.4)
    owl(c, 9.6, 3.95, False)
    c.polygon([(12.3, 4.55), (8.3, 5.7), (8.3, 1.6)], fill="#FEF3C7", color=None, layer=BACK)
    c.segment((12.45, 0.7), (12.45, 4.4), color=INK, width=2.0)
    c.polygon([(12.2, 4.2), (12.75, 4.45), (12.75, 5.0), (12.2, 4.95)], fill="#FDE68A", color="#D97706", width=1.3, layer=MARK)
    words(c, 3.4, 0.25, "The owl hunts.")
    words(c, 10.1, 0.25, "The owl sits under a lamp.")


@figure("p10-09-jobs-of-tracers", size=(FULL, 2.6), aspect="auto", kind="drawing", alt="Four small pictures. A field with ground water below it, mark nitrogen-15. A closed tank with a stirrer and a counter outside, mark: gamma rays. A breath from a mouth, mark carbon-13 or carbon-14. Grass beside a road with a car, mark: the missing carbon-14.")
def jobs(c):
    """P10, Chapter 9, fig:fol-jobs."""
    page(c, FULL, 2.6)
    # the field
    c.polygon([(0.2, 2.3), (3.0, 2.3), (3.0, 3.9), (0.2, 3.9)], fill="#D9C4A5", color=None, layer=BACK)
    c.polygon([(0.2, 1.9), (3.0, 1.9), (3.0, 2.5), (0.2, 2.5)], fill=tint(WATER, 0.6), color=None, layer=BACK)
    for x in (0.6, 1.15, 1.7, 2.25, 2.7):
        c.segment((x, 3.9), (x, 4.8), color=GREEN, width=1.5)
        for s in (-1, 1):
            c.segment((x, 4.2), (x + 0.18 * s, 4.55), color=GREEN, width=1.2)
    atom(c, 0.9, 3.55, 0.1, True, SILENT)
    way(c, (0.9, 3.3), (0.9, 2.6), color=SILENT)
    way(c, (1.4, 3.55), (1.68, 4.05), color=SILENT)
    # the tank
    c.rounded_rect(4.05, 2.2, 5.85, 4.8, 0.25, color=INK, fill="#E8EAED", width=1.8, layer=FILL)
    c.segment((4.95, 3.0), (4.95, 5.2), color=INK, width=1.3)
    c.segment((4.6, 3.0), (5.3, 3.0), color=INK, width=2.4)
    way(c, (3.5, 4.4), (4.0, 4.4), color=GREY)
    way(c, (5.9, 2.6), (6.4, 2.6), color=GREY)
    atom(c, 5.45, 3.6, 0.1, True, GREEN)
    wavy(c, (5.6, 3.65), (6.5, 3.95), color=GREEN, width=1.1, amp=0.07)
    c.rounded_rect(6.5, 3.6, 6.95, 4.4, 0.08, color=INK, fill="white", width=1.2, layer=FILL)
    # the breath
    c.path([(8.05, 5.0), (8.15, 4.45), (8.5, 4.1), (8.2, 3.95), (8.3, 3.75), (8.1, 3.6), (8.25, 3.45), (8.1, 3.05), (7.7, 2.95), (7.7, 2.2)], color=INK, width=1.6, smooth=True)
    for k, (x, y) in enumerate(((8.75, 3.7), (9.15, 3.95), (9.2, 3.45), (9.6, 3.7), (9.75, 4.15), (9.75, 3.2))):
        atom(c, x, y, 0.09, k in (1, 5), SILENT)
    # the road
    c.polygon([(10.4, 2.2), (13.2, 2.2), (13.2, 2.75), (10.4, 2.75)], fill="#9CA3AF", color=None, layer=BACK)
    c.polygon([(11.5, 2.95), (13.0, 2.95), (13.0, 3.4), (12.65, 3.45), (12.4, 3.85), (11.9, 3.85), (11.7, 3.45), (11.5, 3.4)], fill=tint(WARM, 0.6), color=INK, width=1.1, layer=FILL)
    for x in (11.85, 12.65):
        c.circle((x, 2.92), 0.17, color=INK, fill="white", width=1.4, layer=MARK)
    for k in range(6):
        x = 10.45 + 0.13 * k
        c.segment((x, 2.75), (x + 0.08 * (-1) ** k, 3.5 + 0.12 * (k % 3)), color=GREEN, width=1.5)
    for x, y in ((11.25, 3.2), (11.05, 3.65), (11.35, 4.0)):
        atom(c, x, y, 0.09)
    for x, one, two, three_ in ((1.6, "nitrogen-15", "Does it leak into", "the water?"), (5.05, "gamma rays", "Is a corner", "dead?"), (8.6, "carbon-13", "Was the drink", "taken apart?"), (11.8, "no carbon-14", "How much of the air", "is from cars?")):
        words(c, x, 1.5, one, color=SILENT if "gamma" not in one else GREEN)
        words(c, x, 0.95, two)
        words(c, x, 0.5, three_)
    words(c, 1.6, 5.55, "field")
    words(c, 4.95, 5.55, "tank")
    words(c, 8.6, 5.55, "breath")
    words(c, 11.8, 5.55, "road")


@figure("p10-09-click-or-weigh", size=(FULL, 2.7), aspect="auto", kind="graph", alt="Bars on a scale of powers of ten for the smallest number of marked atoms that can be found. Carbon-11 about 700, sodium-24 about 1,300, phosphorus-32 about 21,000, tritium about 7 million, lead-210 about 12 million, carbon-14 about 3 billion, all filled. Carbon-13, open, about 540 trillion.")
def click(c):
    """P10, Chapter 9, fig:fol-click-or-weigh."""
    page(c, FULL, 2.7)
    names = (("C-11", "carbon-11"), ("Na-24", "sodium-24"), ("P-32", "phosphorus-32"), ("H-3", "tritium"), ("Pb-210", "lead-210"), ("C-14", "carbon-14"))
    x0, one, top = 3.0, 0.66, 5.75
    for k in range(0, 16, 3):
        c.segment((x0 + one * k, 1.0), (x0 + one * k, top + 0.4), color=PALE, width=0.7, layer=BACK)
        c.text((x0 + one * k, 0.68), "\\strut " + ("1" if k == 0 else f"$10^{{{k}}}$"), size="footnotesize", tick=True)
    for k, (m, name) in enumerate([*names, ("C-13", "carbon-13")]):
        y = top - 0.72 * k
        n = marks.weighed(1.0) if m == "C-13" else marks.smallest(m)
        words(c, x0 - 0.2, y, name, pos="left")
        c.polygon([(x0, y - 0.2), (x0 + one * math.log10(n), y - 0.2), (x0 + one * math.log10(n), y + 0.2), (x0, y + 0.2)], fill="white" if m == "C-13" else BELL, color=SILENT if m == "C-13" else BELL, width=1.3, layer=FILL)
    words(c, x0 + one * 7.5, 0.22, "marked atoms that must be there")


@figure("p10-09-problem-two-pools", size=(FULL, 2.5), aspect="auto", kind="graph", alt="Three curves after a pulse. A falls from 100 percent all the time. B rises from zero, has its top on the curve of A near 7 minutes, and falls. C rises, crosses A near 7 minutes, goes on rising and has its top later, near 17 minutes.")
def problem(c):
    """P10, Chapter 9, fig:fol-problem-two-pools."""
    page(c, FULL, 2.5)
    p = Plot(c, (1.2, 1.05, 12.3, 5.45), (0, 30), (0, 100))
    p.axes(range(0, 31, 5), (0, 25, 50, 75, 100), "time after the pulse, min", "marked share, percent")
    a, b = 5.0, 10.0
    p.curve(lambda t: 100 * np.exp(-t / a), color=WARM, width=1.9)
    p.curve(lambda t: 100 * a / (b - a) * (np.exp(-t / b) - np.exp(-t / a)), color=BELL, width=1.9)
    p.curve(lambda t: 32 * (t / 17) ** 1.05 * np.exp(1.05 * (1 - t / 17)) * 1.4, color=SILENT, width=1.9, dash="dashed")
    p.text(1.6, 86, "\\textit{A}", color=WARM)
    p.text(12.5, 14.5, "\\textit{B}", color=BELL)
    p.text(18, 51, "\\textit{C}", color=SILENT)
    p.text(29.5, 92, "model", color=GREY, pos="left")


@figure("p10-09-summary-follow-the-atom", size=(FULL, 2.3), aspect="auto", kind="drawing", alt="Four pictures in a row with arrows between them: an atom with a flag, a short pulse, a graph in which one curve goes to 100 percent at time zero, and two schemes with a question mark.")
def summary(c):
    """P10, Chapter 9, fig:fol-summary."""
    page(c, FULL, 2.3)
    mid = (1.55, 5.0, 8.45, 11.9)
    for x, one, two in zip(mid, ("Choose a mark", "Give it for a", "Which substance", "Is there a"), ("that fits.", "short time.", "is the first?", "second story?"), strict=True):
        words(c, x, 1.0, one)
        words(c, x, 0.55, two)
        c.rounded_rect(x - 1.35, 1.6, x + 1.35, 5.2, 0.14, color=PALE, fill="white", width=1.0, layer=BACK)
    for x in mid[:-1]:
        way(c, (x + 1.45, 3.4), (x + 2.0, 3.4), color=GREY)
    for k, (u, v) in enumerate(((-0.75, 2.2), (-0.2, 2.5), (0.5, 2.15), (0.8, 2.7), (-0.8, 3.1), (0.05, 3.2))):
        atom(c, mid[0] + u, v, 0.16, marked=k == 5)
    flag(c, mid[0] + 0.05, 3.5, 0.75)
    x = mid[1]
    c.path([(x - 1.1, 2.3), (x - 0.4, 2.3), (x - 0.4, 4.3), (x + 0.1, 4.3), (x + 0.1, 2.3), (x + 1.1, 2.3)], color=BELL, width=2.0)
    words(c, x + 1.1, 1.95, "time", pos="left", color=GREY)
    x = mid[2]
    c.path([(x - 1.0, 4.8), (x - 1.0, 2.2), (x + 1.1, 2.2)], color=INK, width=1.0)
    t = np.linspace(0, 1, 60)
    for f, col in ((np.exp(-2.2 * t), BELL), (1.75 * (np.exp(-0.7 * t) - np.exp(-2.6 * t)), WARM)):
        c.path(list(zip(x - 1.0 + 2.0 * t, 2.2 + 2.3 * f, strict=True)), color=col, width=1.9)
    x = mid[3]

    def dot(u, v, s, col):
        c.circle((x + u, v), 0.27, color=col, fill=tint(col, 0.85), width=1.2, layer=MARK)
        words(c, x + u, v, "\\textit{" + s + "}", color=col)

    dot(-0.7, 4.5, "A", WARM)
    dot(0.7, 4.5, "B", BELL)
    way(c, (x - 0.35, 4.5), (x + 0.35, 4.5))
    dot(-0.8, 2.6, "X", GREY)
    dot(0.7, 3.1, "A", WARM)
    dot(0.7, 2.1, "B", BELL)
    way(c, (x - 0.48, 2.7), (x + 0.38, 3.02))
    way(c, (x - 0.48, 2.5), (x + 0.38, 2.18))
    words(c, x, 3.72, "or", color=GREY)

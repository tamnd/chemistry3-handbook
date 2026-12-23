"""A1, Chapter 5, fig:abt-turn-question. From the volume to the pH by halving, and from the pH to the volume by one division."""

from _a1_05 import ANALYTE, FLASK, RIGHT, STRUT, TITRANT, dot, draw, graph, page, volume, way

from chb.figlib import FULL, figure

GOAL = 20.0
STEPS, lo, hi = [], 0.0, 14.0
for _ in range(5):
    m = (lo + hi) / 2
    STEPS.append(m)
    lo, hi = (m, hi) if volume(m, FLASK) < GOAL else (lo, m)
assert STEPS[:3] == [7.0, 3.5, 5.25] and f"{volume(5, FLASK):.1f}" == "15.9", STEPS


@figure("a1-05-turn-the-question", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The same curve twice. On the left a vertical line at 20 mL has five numbered guesses for the pH that come nearer and nearer to the curve. On the right a horizontal "
            "line at pH 5 meets the curve once, and the way goes down to 15.9 mL.")
def turned(c):
    page(c, FULL, 2.6)
    for k, box in enumerate(((0.95, 1.15, 6.25, 5.05), (7.8, 1.15, 13.1, 5.05))):
        f = graph(c, (0, 30), (0, 14), box, range(0, 31, 10), range(0, 15, 2))
        draw(c, f, way(lambda p: volume(p, FLASK), 0, 30))
        c.text(((box[0] + box[2]) / 2, 6.2), STRUT + ("What is the pH at 20 mL?" if k == 0 else "How much is in at pH 5?"), color=TITRANT if k == 0 else RIGHT)
        if k == 0:
            c.segment(f(20, 0), f(20, 14), color=TITRANT, width=1.0, dash="dashed")
            for i, m in enumerate(STEPS):
                p = f(20, m)
                dot(c, p, TITRANT, 0.08)
                side = -1 if i in (1, 3) else 1
                if i < 4:
                    c.text((p[0] + 0.13 * side, p[1] + (0.12 if i == 3 else -0.12 if i == 2 else 0)), STRUT + str(i + 1), pos="right" if side > 0 else "left", color=TITRANT, gap=1)
        else:
            v = volume(5, FLASK)
            c.arrow(f(0, 5), f(v - 0.3, 5), color=RIGHT, width=1.5)
            c.arrow(f(v, 4.7), f(v, 0.1), color=RIGHT, width=1.5)
            dot(c, f(v, 5), RIGHT)
            c.text(f(v, 1.6), STRUT + "15.9 mL", pos="right", color=RIGHT)

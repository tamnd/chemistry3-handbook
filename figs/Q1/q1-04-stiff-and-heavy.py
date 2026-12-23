"""Q1, Chapter 4, fig:vib-stiff-and-heavy. The ladder of one spring, of a spring four times as stiff, and of a mass four times as large."""

from _q1_04 import FULL, INK, POTENTIAL, frame, math, page, rungs, text

from chb.figlib import figure

H = 2.8
CASES = (("the same spring and mass", 1, 1), ("spring four times as stiff", 4, 1), ("mass four times as large", 1, 4))
TOP = 6.2


@figure("q1-04-stiff-and-heavy", size=(FULL, H), kind="graph",
        alt="Three valleys side by side with their levels. The middle valley is narrower, and its steps are twice as large as in the first. The last valley has the form of the first one, and its steps are half as large.")
def three(c):
    page(c, FULL, H)
    for i, (words, k, m) in enumerate(CASES):
        x0 = 0.45 + 4.35 * i
        f = frame(c, (-3.7, 3.7), (0, TOP), (x0, 1.0, x0 + 3.75, 6.3))
        edge = math.sqrt(2 * TOP / k)
        f.curve(lambda x, k=k: k * x * x / 2, -edge, edge, color=POTENTIAL, width=1.6)
        step, v = math.sqrt(k / m), 0
        while (v + 0.5) * step < TOP:
            e = (v + 0.5) * step
            w = math.sqrt(2 * e / k)
            rungs(c, f(-w, 0)[0], f(w, 0)[0], [f(0, e)[1]])
            v += 1
        c.arrow(f(0, 0.5 * step), f(0, 1.5 * step), color=INK, width=1.0)
        text(c, *f(0, step), f"{step:g}" if step != 0.5 else "½", INK, "right", gap=3)
        text(c, x0 + 1.87, 0.5, words, INK)

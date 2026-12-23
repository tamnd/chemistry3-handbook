"""Q1, Chapter 4, fig:vib-check-ladder. Three springs with one mass, and force constants in the ratio 1 to 4 to 0.4: which one is the stiffest?"""

from _q1_04 import INK, MOST, POTENTIAL, frame, math, page, rungs, text

from chb.figlib import figure

H = 2.5
CASES = (("A", 1.0), ("B", 4.0), ("C", 0.4))
TOP = 6.2
assert max(CASES, key=lambda p: p[1])[0] == "B"


@figure("q1-04-check-ladder", size=(MOST, H), kind="graph",
        alt="Three valleys with their levels. A has a middle width and six levels in the picture. B is the narrowest and has three levels with wide steps. C is the widest and has many levels that lie close together.")
def three(c):
    page(c, MOST, H)
    for i, (words, k) in enumerate(CASES):
        x0 = 0.3 + 4.15 * i
        f = frame(c, (-5.6, 5.6), (0, TOP), (x0, 0.95, x0 + 3.8, 5.9))
        edge = math.sqrt(2 * TOP / k)
        f.curve(lambda x, k=k: k * x * x / 2, -edge, edge, color=POTENTIAL, width=1.6)
        step, v = math.sqrt(k), 0
        while (v + 0.5) * step < TOP:
            w = math.sqrt(2 * (v + 0.5) * step / k)
            rungs(c, f(-w, 0)[0], f(w, 0)[0], [f(0, (v + 0.5) * step)[1]])
            v += 1
        text(c, x0 + 1.9, 0.45, words, INK, size="normalsize")

"""Q1, Chapter 14, fig:mis-problem-bond-of-a-metal-pair. Two beryllium atoms: the energy against the distance, by one determinant and by all configurations."""

from _q1_14 import BETTER, INK, ONE, frame, page, read, text

from chb.figlib import figure

W, H = 5.0, 3.0


@figure("q1-14-problem-bond-of-a-metal-pair", size=(W, H), kind="graph",
        alt="The energy in electronvolts against the distance from 200 to 800 picometres. The dots are computed, and lines join them. The broken line of one determinant stays above zero everywhere. The full line has a small valley near 250 picometres, 0.08 electronvolts deep. On its right side it rises steeply up to about 350 picometres and then slowly, with a shoulder.")
def pair(c):
    page(c, W, H)
    r = read("be2")
    x = [100 * q["R_angstrom"] for q in r]
    one, two = ([q[k] / 1000 for q in r] for k in ("one_cp_meV", "all_cp_meV"))
    f = frame(c, (200, 800), (-0.12, 0.3), (1.5, 0.95, 11.6, 6.6))
    f.axes("", "", xticks=range(200, 801, 100), yticks=(-0.1, 0, 0.1, 0.2, 0.3), yticklabels=["$-0.1$", "0", "0.1", "0.2", "0.3"], over=(0.1, 0.2))
    c.segment(f(200, 0), f(800, 0), color=INK, width=0.8)
    for v, col, dash, words, at in ((one, ONE, "dashed", "one determinant", (350, 0.23)), (two, BETTER, "solid", "all configurations", (450, -0.06))):
        p = [(a, b) for a, b in zip(x, v) if b <= 0.3]
        f.curve(([a for a, _ in p], [b for _, b in p]), color=col, width=2.0, dash=dash)
        for q in p:
            c.circle(f(*q), 0.11, n=40, color=col, fill=col)
        text(c, *f(*at), words, col, "right", gap=0)
    text(c, 0.2, 7.1, "energy in eV", INK, "right", gap=0)
    text(c, *f(500, -0.12), "distance in pm", INK, "below", gap=20)

"""Q2, Chapter 10, fig:irn-score. The likeness of the four pairs for many widths."""

from _q2_10 import EXACT, FULL, HYBRID, curve, ethanol_lines, films, graph, lines, np, page, sqrt, through, words

from chb.figlib import figure


@figure("q2-10-score-of-a-pair", size=(FULL, 3.0), kind="graph",
        alt="A graph with the width from 10 to 120 across and the likeness from 0 to 1 upward. Four curves: bottle A with the ether and bottle B with ethanol "
            "lie high, the two wrong pairs lie lower.")
def fig(c):
    page(c, FULL, 3.0)
    f = graph(c, (1.5, 1.35, 9.6, 6.6), (0, 120), (0, 1), (0, 20, 40, 60, 80, 100, 120), (0, 0.2, 0.4, 0.6, 0.8, 1), "width / cm$^{-1}$", "likeness", low=0.85)
    ends = []
    for letter, film in (("A", "dimethyl-ether"), ("B", "ethanol")):
        got = [(w, v) for w, v in films(film) if 700 <= w <= 1600]
        grid, a = [w for w, _ in got], np.array([v for _, v in got])
        for name, which in (("dimethyl ether", lines("dimethyl-ether")), ("ethanol", ethanol_lines())):
            line = []
            for width in range(10, 121, 5):
                b = np.array([v for _, v in curve(which, width, 0.960, grid)])
                line.append((width, float(a @ b / sqrt((a @ a) * (b @ b)))))
            right = (letter == "A") == (name == "dimethyl ether")
            through(c, f, line, color=HYBRID if right else EXACT, dash="solid" if letter == "A" else "dashed", width=1.8)
            ends.append([f(120, line[-1][1])[1], f"{letter} with {name}", HYBRID if right else EXACT])
    ends.sort(key=lambda t: t[0])
    for p, q in zip(ends, ends[1:]):
        q[0] = max(q[0], p[0] + 0.48)
    for y, name, hue in ends:
        words(c, 9.8, y, name, pos="right", color=hue)

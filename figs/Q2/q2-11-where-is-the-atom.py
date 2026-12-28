"""Q2, Chapter 11, fig:chg-bond. The density of methanol along the line through carbon and oxygen."""

from _q2_11 import BACK, FIELD, FULL, GREY, HYBRID, MARK, SMALL, atoms, bond, graph, log10, np, page, through, words

from chb.figlib import figure


@figure("q2-11-where-is-the-atom", size=(FULL, 2.4), kind="graph",
        alt="A curve on a scale of powers of ten. It has two sharp peaks, a lower one at carbon and a higher one at oxygen, and falls off on both sides. Between them is a "
            "smooth low place with a mark. No jump and no edge.")
def fig(c):
    page(c, FULL, 2.4)
    x, d = bond()
    f = graph(c, (1.3, 1.25, 13.1, 5.2), (-150, 300), (-3, 3), range(-100, 301, 100), [-2, 0, 2], "place on the line, pm", "density, electrons in a cube of 53 pm")
    o = 100 * next(p for s, p in atoms("methanol") if s == "O")[0]
    through(c, f, list(zip(x, np.log10(d))), color=HYBRID, width=1.8)
    m = (x > 25) & (x < o - 20)
    i = int(np.argmin(np.where(m, d, 9e9)))
    for u, s in ((0, "C"), (o, "O")):
        c.segment(f(u, -3), f(u, 3), color=GREY, width=0.7, dash="dashed", layer=BACK)
        words(c, f(u, 0)[0] + 0.12, 5.0, s, pos="right")
    c.circle(f(x[i], log10(d[i])), 0.09, color=FIELD, fill="white", width=1.3, layer=MARK)
    words(c, f(x[i], 0)[0], f(0, log10(d[i]))[1] - 0.35, f"lowest place, {d[i]:.2f}", size=SMALL, color=FIELD)

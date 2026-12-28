"""Q2, Chapter 11, fig:chg-bond. The density of water along the line through oxygen and one hydrogen atom."""

from _q2_11 import BACK, FIELD, FULL, GREY, HYBRID, MARK, SMALL, atoms, density_of_water, graph, log10, np, page, through, words

from chb.figlib import figure


@figure("q2-11-where-is-the-atom", size=(FULL, 2.4), kind="graph",
        alt="A curve on a scale of powers of ten. It has a sharp peak at oxygen, falls on both sides, lies nearly flat on the way to hydrogen and falls again behind it. A mark stands "
            "at a shallow low place on the flat part. No jump and no edge.")
def fig(c):
    page(c, FULL, 2.4)
    h = np.array(atoms("water")[1][1])
    end = 100 * float(np.linalg.norm(h))
    x = np.arange(-150, 251, 0.5)
    d = density_of_water(x[:, None] / 100 * h / (end / 100))
    f = graph(c, (1.3, 1.25, 13.1, 5.2), (-150, 250), (-3, 3), range(-100, 251, 50), [], "place on the line, pm from oxygen", "density, electrons in a cube of 53 pm")
    for v, s in ((-2, "0.01"), (0, "1"), (2, "100")):
        c.segment(f(-150, v), f(250, v), color=GREY, width=0.3, layer=BACK)
        words(c, f(-150, v)[0] - 0.12, f(0, v)[1], s, pos="left", size=SMALL)
    through(c, f, list(zip(x, np.log10(d))), color=HYBRID, width=1.8)
    i = int(np.argmin(np.where((x > 30) & (x < 85), d, 9e9)))
    j = int(np.argmax(np.where((x > x[i]) & (x < end), d, 0)))
    assert (round(float(x[i])), round(float(d[i]), 3), round(float(d[j]), 3)) == (73, 0.37, 0.381)
    for u, s in ((0, "O"), (end, "H")):
        c.segment(f(u, -3), f(u, 3), color=GREY, width=0.7, dash="dashed", layer=BACK)
        words(c, f(u, 0)[0] + 0.12, 5.0, s, pos="right")
    c.circle(f(x[i], log10(d[i])), 0.09, color=FIELD, fill="white", width=1.3, layer=MARK)
    words(c, f(x[i], 0)[0] - 0.55, f(0, log10(d[i]))[1] - 0.38, f"lowest place, {d[i]:.2f}", size=SMALL, color=FIELD)

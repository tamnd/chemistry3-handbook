"""Q2, Chapter 9, fig:spr-no-break. The true curve of the bond of hydrogen and a spring with the same bottom."""

from _q2_09 import BOHR, EXACT, FIELD, FULL, GREY, HARTREE, computed, graph, np, page, rows, through, words

from chb.figlib import figure


@figure("q2-09-spring-that-cannot-break", size=(FULL, 3.0), kind="graph",
        alt="Energy of the hydrogen molecule against the distance of its two protons, from 50 to 260 picometres. The spring and the true curve have the "
            "same bottom at 74 picometres. The true curve bends over and comes to 454 kilojoules per mole, where the bond is broken. The spring climbs "
            "without an end: at 148 picometres, twice the length, it is at about 950 and the true curve at about 270.")
def fig(c):
    page(c, FULL, 3.0)
    p = [(float(r["R_bohr"]), float(r["E_all"])) for r in rows("Q1/bonds-hf/extract/h2-curve.csv")]
    poly = np.polyfit([r for r, _ in p[:6]], [e for _, e in p[:6]], 5)
    r0 = min((r for r in np.roots(np.polyder(poly)) if abs(r.imag) < 1e-9), key=lambda r: abs(r - 1.4)).real
    low, bend = np.polyval(poly, r0), np.polyval(np.polyder(poly, 2), r0)
    deep, k = HARTREE * (p[-1][1] - low), HARTREE * bend / 2 / BOHR ** 2
    twice = np.polyval(np.polyfit([r for r, _ in p[6:11]], [e for _, e in p[6:11]], 4), 2 * r0)
    a, b = k * (r0 * BOHR) ** 2, HARTREE * (twice - low)
    print("length", r0 * BOHR, "k", k, "deep", deep, "spring at twice", a, "true at twice", b)
    assert (round(r0 * BOHR), round(deep), round(a, -1), round(b, -1)) == (74, 454, 950, 270), (a, b)
    f = graph(c, (1.4, 1.35, 10.2, 6.75), (40, 260), (0, 1100), (50, 100, 150, 200, 250), (0, 200, 400, 600, 800, 1000), "distance of the two protons / pm", "energy above the lowest point / (kJ/mol)")
    c.segment(f(40, deep), f(260, deep), color=GREY, width=0.8, dash="dashed")
    through(c, f, [(40 + 0.5 * i, k * (40 + 0.5 * i - r0 * BOHR) ** 2) for i in range(300)], width=2.0)
    q = [(r * BOHR, HARTREE * (e - low)) for r, e in p]
    c.path([f(x, y) for x, y in q if x < 260 and y < 1100], color=EXACT, width=1.4, smooth=True)
    computed(c, [f(x, y) for x, y in q if x < 260 and y < 1100], color=EXACT)
    c.path([f(2 * r0 * BOHR, b), f(2 * r0 * BOHR, a)], color="ink", width=1.1, arrow="<->")
    words(c, 10.4, f(0, deep)[1] + 0.05, "broken: 454", pos="right", color=GREY)
    words(c, f(172, 0)[0], f(0, 1000)[1], "the spring", pos="right", color=FIELD)
    words(c, f(195, 0)[0], f(0, 330)[1], "the bond", pos="right", color=EXACT)
    words(c, f(152, 0)[0], f(0, 640)[1], "twice the length", pos="right")

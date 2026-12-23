"""Q1, Chapter 7, fig:gue-three-ways. Hydrogen from one to four bells: the functions near the nucleus and the energies."""

from _q1_07 import BELLS, FULL, GREY, INK, SUMS, TOTAL, bells, frame, np, page, right, text

from chb.figlib import figure

H = 3.0
E = [float(SUMS[n]["energy_hartree"]) for n in (1, 2, 3, 4)]
assert [round(e, 5) for e in E] == [-0.42441, -0.48581, -0.49698, -0.49928]
DASH = ("dotted", "dash dot", "densely dashed", "solid")


@figure("q1-07-three-ways-for-one-atom", size=(FULL, H), kind="graph",
        alt="Left: near the nucleus the sums of one, two, three and four bells climb step by step toward the sharp tip of the right function. All have a round top. Right: the energies minus 0.424, minus 0.486, minus 0.497 "
            "and minus 0.499 hartree come down toward a line at minus 0.5.")
def ways(c):
    page(c, FULL, H)
    f = frame(c, (-1.5, 1.5), (0, 0.6), (1.0, 1.1, 6.4, 6.6))
    f.axes("", r"\phi", xticks=[-1, 0, 1], yticks=[0, 0.2, 0.4, 0.6], over=0.15)
    text(c, 3.7, 0.25, "distance (bohr)", INK)
    xs = np.linspace(-1.5, 1.5, 601)
    c.path([f(x, right(x)) for x in xs], color=TOTAL, width=1.0, dash="dashed")
    for n in (1, 2, 3, 4):
        c.path([f(x, bells(n)(abs(x))) for x in xs], color=BELLS[n - 1], width=1.6, dash=DASH[n - 1])
    for n, y in ((1, 0.045), (2, 0.105), (3, 0.165), (4, 0.225)):
        a = f(-0.55, y)
        c.segment(a, a + np.array([0.8, 0]), color=BELLS[n - 1], width=1.6, dash=DASH[n - 1])
        text(c, a[0] + 0.9, a[1], f"{n} bell" + ("s" if n > 1 else ""), INK, "right", gap=0)
    g = frame(c, (0.5, 4.5), (-0.51, -0.41), (8.5, 1.1, 12.9, 6.6))
    g.axes("", r"E/E_\mathrm{h}", xticks=[1, 2, 3, 4], yticks=[-0.5, -0.48, -0.46, -0.44, -0.42], over=0.15)
    text(c, 10.7, 0.25, "number of bells", INK)
    c.segment(g(0.5, -0.5), g(4.5, -0.5), color=TOTAL, width=1.4)
    c.path([g(n, e) for n, e in enumerate(E, 1)], color=GREY, width=0.8)
    for n, e in enumerate(E, 1):
        c.point(g(n, e), color=BELLS[n - 1] if n > 1 else GREY, r=3.0)

"""Q1, Chapter 13, fig:scf-mean-of-the-other. The push of a point and the push of a cloud along a line through a helium atom."""
from _q1_13 import BACK, FILL, FULL, ONE, TOTAL, TWO, frame, math, np, page, tint

from chb.figlib import figure

Z = 1.6875


def cloud(x):
    r = abs(x)
    return Z if r < 1e-9 else 1 / r - math.exp(-2 * Z * r) * (Z + 1 / r)


@figure("q1-13-mean-of-the-other", size=(FULL, 2.9), kind="graph",
        alt="Energy of the push in hartree, up to 3, against the place on a line through the nucleus from minus 3 to 3 bohr. A dashed orange curve grows without end at 0.5 bohr, where the other electron is drawn as a point. "
            "A full blue curve is a low round hill with its top at the nucleus, 1.69. It has 0.91 at 1 bohr and 0.50 at 2 bohr. At the left end the two curves lie close together.")
def push(c):
    page(c, FULL, 2.9)
    assert [round(cloud(x), 2) for x in (0, 1, 2)] == [1.69, 0.91, 0.50]
    f = frame(c, (-3, 3), (0, 3), (1.0, 1.0, 11.6, 6.6))
    f.axes("x", r"\text{push}", "a_0", r"E_\mathrm{h}", xticks=range(-3, 4), yticks=(0, 1, 2, 3))
    # the cloud on the axis: the darker, the denser
    for r in np.linspace(1.5, 0.1, 15):
        c.polygon([f(-r, 0), f(r, 0), f(r, 0) + (0, 0.3), f(-r, 0) + (0, 0.3)], color=None, fill=tint(ONE, 0.30 + 0.66 * (1 - math.exp(-1.6 * r))), layer=BACK)
    f.curve(cloud, -3, 3, color=ONE, width=1.8, n=400)
    f.curve(lambda x: 1 / abs(x - 0.5), -3, 0.5 - 1 / 3, color=TWO, width=1.5, dash="dashed")
    f.curve(lambda x: 1 / abs(x - 0.5), 0.5 + 1 / 3, 3, color=TWO, width=1.5, dash="dashed")
    c.circle(f(0, 0) + (0, 0.15), 0.13, color="white", fill=TOTAL, width=0.6, layer=FILL)
    c.circle(f(0.5, 0) + (0, 0.15), 0.11, color="white", fill=TWO, width=0.8, layer=FILL)
    for x, words in ((1, "0.91"), (2, "0.50")):
        f.point(x, cloud(x), color=ONE)
        c.text(f(x, cloud(x)), words, pos="below left", color=ONE, size="footnotesize", tick=True)
    f.point(0, Z, color=ONE)
    c.text(f(0, Z), "1.69", pos="above left", color=ONE, size="footnotesize", tick=True)
    c.text(f(1.02, 2.6), "the other electron", pos="right", color=TWO)
    c.text(f(1.02, 2.35), "is a point", pos="right", color=TWO)
    c.text(f(-2.9, 2.0), "the other electron", pos="right", gap=0, color=ONE)
    c.text(f(-2.9, 1.75), "is a cloud", pos="right", gap=0, color=ONE)
    c.path([f(-1.85, 1.72), f(-0.75, cloud(0.75) + 0.05)], color=ONE, width=0.7)

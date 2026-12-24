"""Q1, Chapter 14, fig:mis-they-dodge. The chance for the second electron of helium when the first one is found 0.6 bohr from the nucleus."""

from _q1_14 import BETTER, FULL, INK, ONE, WALL, electron, frame, nucleus, page, read, text

from chb.figlib import figure

H = 2.9


@figure("q1-14-they-dodge", size=(FULL, H), kind="graph",
        alt="Two hills over a line through the nucleus. The broken one is equal on both sides. The full one is lower on the right, where the first electron was found, with a flat dent there, and higher on the left.")
def dodge(c):
    page(c, FULL, H)
    r = read("dodge")
    z, one, two = ([q[k] for q in r] for k in ("z_bohr", "one", "all"))
    top = max(two)
    f = frame(c, (-2, 2), (0, 1.1 * top), (0.6, 1.5, 12.9, 6.3))
    s = [i for i, v in enumerate(z) if -2 <= v <= 2]
    at = {round(v, 2): i for i, v in enumerate(z)}
    assert abs(one[at[0.6]] - one[at[-0.6]]) < 1e-6 and two[at[0.6]] < one[at[0.6]] and two[at[-0.6]] > one[at[-0.6]]
    f.curve(([z[i] for i in s], [one[i] for i in s]), color=ONE, width=1.9, dash="dashed")
    f.curve(([z[i] for i in s], [two[i] for i in s]), color=BETTER, width=2.1)
    c.arrow(f(-2, 0), (13.2, 1.5), color=INK, width=0.8)
    for v in (-2, -1, 1, 2):
        c.tick(f(v, 0), (0, 1))
        text(c, *f(v, 0), f"{v}" if v > 0 else rf"${v}$", INK, "below", gap=5)
    nucleus(c, *f(0, 0), 0.2, "2+")
    x = f(0.6, 0)[0]
    c.segment((x, 1.5), (x, 6.3), color=WALL, width=0.8, dash="dotted")
    electron(c, x, 1.5, 0.17, INK)
    text(c, x + 0.1, 6.35, "the first electron is here", INK, "right", gap=0)
    text(c, 6.75, 0.55, "place of the second electron in bohr", INK)
    c.segment((0.7, 6.6), (1.5, 6.6), color=ONE, width=1.9, dash="dashed")
    text(c, 1.6, 6.6, "one determinant", INK, "right", gap=0)
    c.segment((0.7, 6.05), (1.5, 6.05), color=BETTER, width=2.1)
    text(c, 1.6, 6.05, "all configurations", INK, "right", gap=0)

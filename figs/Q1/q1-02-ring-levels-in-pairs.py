"""Q1, Chapter 2, fig:box-ring-levels-in-pairs. Six electrons in a chain and on a ring, both 0.834 nm long."""

from _q1_02 import BOX, FULL, INK, KINETIC, MINUS, PLUS, TOTAL, frame, hard, level, math, np, page, text, upright

from chb.figlib import figure

H = 3.3
L = 6 * 0.139
UNIT = 4 * BOX / L ** 2
assert (round(UNIT, 2), round(3 * UNIT, 1)) == (2.16, 6.5)


@figure("q1-02-ring-levels-in-pairs", size=(FULL, H), kind="graph",
        alt="One energy axis up to 9 electronvolts. Left, a chain with levels at 0.54, 2.16, 4.87 and 8.65: three are filled with two electrons each. Right, a ring with one level at zero, two at 2.16 and two at 8.65: the "
            "level at zero and both at 2.16 are filled. Small rings show the nodes: none, two in two different directions, and four.")
def pairs(c):
    page(c, FULL, H)
    f = frame(c, (0, 10), (-0.4, 9.4), (1.0, 0.95, 13.2, 7.4))
    upright(c, f, (0, 2, 4, 6, 8), grid=False)

    def full(x, y):
        for d in (-0.15, 0.15):
            c.circle((x + d, y), 0.1, n=30, color=TOTAL, fill=TOTAL)

    a, b = 1.8, 4.4
    hard(c, a, b, f(0, 0)[1], f(0, 9.4)[1], w=0.25)
    for j in range(1, 5):
        y = f(0, level(j, L))[1]
        c.segment((a, y), (b, y), color=TOTAL, width=1.6 if j < 4 else 0.9, dash="solid" if j < 4 else "dashed")
        if j < 4:
            full((a + b) / 2, y)
        text(c, b + 0.28, y, str(j), INK, "right", gap=2)
    r = 0.36
    for j in (0, 1, -1, 2, -2):
        y = f(0, UNIT * j * j)[1]
        w = 1.5
        x0 = 7.85 if j == 0 else 6.7 if j > 0 else 9.0
        c.segment((x0, y), (x0 + w, y), color=TOTAL, width=1.6 if abs(j) < 2 else 0.9, dash="solid" if abs(j) < 2 else "dashed")
        if abs(j) < 2:
            full(x0 + w / 2, y)
        cx, cy = x0 + w / 2, y + 0.62
        if j == 0:
            cx, cy = 9.9, y + 0.15
        if abs(j) == 2:
            cy = y - 0.62
        for k in range(max(1, 2 * abs(j))):                       # the pieces between the nodes, with their signs
            if j == 0:
                c.circle((cx, cy), r, n=60, color=PLUS, width=2.0)
                break
            s = math.pi / (2 * abs(j)) if j > 0 else 0.0
            t0 = s + k * math.pi / abs(j)
            up = k % 2 == 0
            c.path([(cx + r * math.cos(t), cy + r * math.sin(t)) for t in np.linspace(t0, t0 + math.pi / abs(j), 24)], color=PLUS if up else MINUS, width=2.0,
                   dash="solid" if up else "dashed")
            c.circle((cx + r * math.cos(t0), cy + r * math.sin(t0)), 0.06, n=20, color=INK, fill=INK)
    for e, t in ((0, "$j = 0$"), (1, r"$j = \pm 1$"), (4, r"$j = \pm 2$")):
        text(c, 10.75, f(0, UNIT * e)[1], t, INK, "right", gap=2)
    c.arrow((8.6, f(0, UNIT)[1]), (8.6, f(0, 4 * UNIT)[1]), color=KINETIC, width=1.3)
    text(c, 8.6, f(0, 2.3 * UNIT)[1], "6.5 eV", KINETIC, "right", gap=4)
    c.arrow((3.7, f(0, level(3, L))[1]), (3.7, f(0, level(4, L))[1]), color=KINETIC, width=1.3)
    text(c, 3.7, f(0, 6.6)[1], "3.8 eV", KINETIC, "left", gap=4)
    text(c, (a + b) / 2, 0.45, "a chain", INK)
    text(c, 8.6, 0.45, "a ring", INK)

"""Q1, Chapter 5, fig:hat-size-of-angle-is-no-place. The function of the angle for p_z, its square, and a cut through the cloud of 2p_z."""

from _q1_05 import FILL, FULL, INK, MINUS, PLUS, SQUARE, cut, mark, math, np, page, proton, psi, text, tint

from chb.figlib import figure

H = 2.5
TOP, HALF = 3.6, 10.0                                             # the height of the middle, and the half side of the cut in bohr


@figure("q1-05-size-of-angle-is-no-place", size=(FULL, H), kind="orbital",
        alt="Three pictures of p along z. First, two round circles that touch, a plus above and a minus below. Second, two slim drops in purple with no sign. Third, a cut through a cloud: two soft patches, flat where they face each "
            "other, thick near the nucleus and pale outside.")
def three(c):
    page(c, FULL, H)
    t = np.linspace(0, 2 * math.pi, 361)
    r = np.cos(t)
    k = 2.1
    for up, col, dash in ((1, PLUS, "solid"), (-1, MINUS, "dashed")):
        pts = [(2.2 + 0.5 * k * math.sin(a), TOP + up * 0.5 * k + 0.5 * k * math.cos(a)) for a in t]
        c.path(pts, closed=True, color=col, fill=tint(col, 0.82), width=1.4, dash=dash)
        mark(c, 2.2, TOP + up * 0.5 * k, up > 0, col=col)
    c.path([(6.7 + k * v * v * math.sin(a), TOP + k * v * v * math.cos(a)) for a, v in zip(t, r)], closed=True, color=SQUARE, fill=tint(SQUARE, 0.78), width=1.4)
    s = 2.1 / HALF
    cut(c, (11.2, TOP), s, lambda x, z: psi(2, 1, "pz", x, 0 * x, z) ** 2, HALF, colours=(SQUARE, SQUARE), steps=(0.01, 0.04, 0.1, 0.22, 0.42, 0.7))
    proton(c, 11.2, TOP, r=0.08, words="")
    for x, a, b in ((2.2, "the angle", r"$\cos\theta$"), (6.7, "its square", r"$\cos^2\theta$"), (11.2, "a cut through the cloud", r"$R(r)^2\cos^2\theta$")):
        text(c, x, 0.85, a, INK)
        text(c, x, 0.35, b, INK)
    for x in (4.45, 8.75):
        c.segment((x, 0.4), (x, 6.0), color="light", width=0.6, layer=FILL)

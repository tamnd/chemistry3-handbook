"""M2, Chapter 7, fig:rtb-summary. The chapter in six small pictures: two, six, many, band, density, gap."""

from _m2_bands import (
    BACK,
    BAND,
    FULL,
    FULLC,
    band,
    chain,
    crowd,
    figure,
    ladder,
    math,
    np,
    page,
    pair_band,
    ring,
    say,
    tint,
)

S, Y = 0.95, 3.5


@figure("m2-07-summary-band", size=(FULL, 2.7), kind="drawing",
        alt="Six small pictures between the same two dashed lines. Two atoms: two levels. Six: the levels of a ring. Many: thirty thin lines. A band: a rising curve over k. The "
            "density: a curve with horns at both ends. Two links: two curves with a gap between them. The lower half is filled everywhere.")
def summary(c):
    page(c, FULL, 2.7)
    for v in (-2, 2):
        c.segment((0.3, Y + S * v), (13.2, Y + S * v), color="muted", width=0.7, dash="dashed", layer=BACK)
    xs = [1.25 + 2.2 * i for i in range(6)]
    ladder(c, xs[0], Y, S, [-1, 1], electrons=2, arrows=True, w=0.8)
    ladder(c, xs[1], Y, S, ring(6), electrons=6, arrows=True, w=0.6)
    ladder(c, xs[2], Y, S, chain(30), electrons=30, w=1.2, thin=True, width=0.9)
    t = np.linspace(0, math.pi, 80)
    for part, ink in ((t[t <= math.pi / 2], FULLC), (t[t >= math.pi / 2 - 0.03], BAND)):
        c.path([(xs[3] - 0.7 + 1.4 * v / math.pi, Y + S * band(v)) for v in part], color=ink, width=2.0)
    e = np.linspace(-1.97, 1.97, 300)
    for part, ink in ((e[e <= 0], FULLC), (e[e >= 0], BAND)):
        pts = [(xs[4] - 0.75 + 0.27 * float(crowd(v)), Y + S * v) for v in part]
        c.path(pts, color=ink, width=1.8)
        c.polygon([(xs[4] - 0.75, pts[0][1]), *pts, (xs[4] - 0.75, pts[-1][1])], color=None, fill=tint(ink, 0.8), layer=BACK)
    for s, ink in ((-1, FULLC), (1, BAND)):
        c.path([(xs[5] - 0.7 + 1.4 * v / math.pi, Y + S * s * float(pair_band(v, 1.25, 0.75))) for v in t], color=ink, width=2.0)
    for x, a, b in zip(xs, ("two atoms", "six in a ring", "many", "a name", "a crowd", "two links"),
                       ("two levels", "six levels", "a full ladder", "for each wave", "at both ends", "a gap"), strict=True):
        say(c, x, 1.0, a, b)

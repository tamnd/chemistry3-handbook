"""M2, Chapter 7, fig:rtb-gap. The band of a chain with equal links, and the two bands with unequal links. The still picture of interactive/gap-opens."""

from _m2_bands import (
    BACK,
    BAND,
    FULL,
    FULLC,
    figure,
    math,
    np,
    page,
    pair_band,
    pl,
    say,
    tint,
)

CASES = [(2.0, 2.0), (2.2, 1.8), (2.6, 1.4)]
assert [round(2 * abs(p - q), 1) for p, q in CASES] == [0, 0.8, 2.4]


@figure("m2-07-gap-opens", size=(FULL, 3.0), kind="graph",
        alt="Three drawings of energy over k for a chain that is described with two atoms in each step. With links of 2.0 and 2.0 electronvolts the two curves touch at the right. "
            "With 2.2 and 1.8 they leave a gap of 0.8 electronvolts. With 2.6 and 1.4 the gap is 2.4 electronvolts. The lower curve is filled.")
def gap(c):
    page(c, FULL, 3.0)
    t = np.linspace(0, math.pi, 120)
    for i, (p, q) in enumerate(CASES):
        x0 = 1.5 + 4.1 * i
        f = pl.Frame(c, (0, math.pi), (-4.6, 4.6), box=(x0, 1.0, x0 + 2.5, 6.0))
        c.path([(x0, 1.0), (x0, 6.25)], color="ink", width=0.9, arrow="->")
        c.path([(x0, 1.0), (x0 + 2.8, 1.0)], color="ink", width=0.9, arrow="->")
        c.label((x0 + 2.8, 1.0), "k", pos="right", gap=3)
        c.label((x0, 0.95), "0", pos="below", gap=2, size="footnotesize")
        c.segment(f(math.pi, -4.6), (x0 + 2.5, 0.9), color="ink", width=0.8)
        c.label((x0 + 2.5, 0.95), r"\pi/2a", pos="below", gap=2, size="footnotesize")
        for v in (-4, -2, 0, 2, 4):
            c.segment((x0 - 0.08, f(0, v)[1]), (x0, f(0, v)[1]), color="ink", width=0.8)
            c.text((x0 - 0.1, f(0, v)[1]), str(v).replace("-", "\N{MINUS SIGN}"), pos="left", gap=2, size="footnotesize")
        up = pair_band(t, p, q)
        c.path([f(a, b) for a, b in zip(t, up, strict=True)], color=BAND, width=1.8)
        c.path([f(a, -b) for a, b in zip(t, up, strict=True)], color=FULLC, width=2.6)
        g = 2 * abs(p - q)
        if g:
            c.polygon([f(0, -g / 2), f(math.pi, -g / 2), f(math.pi, g / 2), f(0, g / 2)], color=None, fill=tint(BAND, 0.88), layer=BACK)
            c.label(f(1.1, 0), rf"E_\mathrm{{g}} = {g:.1f}", pos="center")
        else:
            say(c, *f(1.1, 0), "no gap")
        c.label((x0 + 1.25, 7.1), rf"{p:.1f} \text{{ and }} {q:.1f}", pos="center")
    c.text((0.15, 7.1), r"\strut links", pos="right", gap=0)
    say(c, 0.15, 6.45, "in eV", pos="right", gap=0)

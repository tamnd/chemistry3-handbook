"""M2, Chapter 7, fig:rtb-problem-density. The density of states of a chain with links of 1.5 and 1.0 eV, for a problem."""

from _m2_bands import BACK, BAND, FULL, FULLC, figure, np, page, pl, say, tint

ONE, TWO = 1.5, 1.0
LOW, HIGH = abs(ONE - TWO), ONE + TWO


def crowd2(e):
    """Up to a factor: levels in a small step of energy at the height e in eV, for a chain with two links."""
    e = np.abs(e)
    return e / np.sqrt((e * e - LOW**2) * (HIGH**2 - e * e))


assert (LOW, HIGH) == (0.5, 2.5)


@figure("m2-07-problem-density", size=(FULL, 2.8), kind="graph",
        alt="A density of states drawn to the right over an energy axis from minus 3 to 3 electronvolts. There are two parts, from minus 2.5 to minus 0.5 and from 0.5 to 2.5, each "
            "with a horn at both ends. The lower part is filled. Between them there is nothing.")
def density(c):
    page(c, FULL, 2.8)
    f = pl.Frame(c, (0, 3.2), (-3, 3), box=(4.0, 0.9, 9.6, 6.4))
    c.path([f(0, -3), (4.0, 6.7)], color="ink", width=0.9, arrow="->")
    c.path([f(0, -3), (9.9, 0.9)], color="ink", width=0.9, arrow="->")
    for v in np.arange(-3, 3.1, 0.5):
        whole = float(v).is_integer()
        c.segment((4.0 - (0.14 if whole else 0.08), f(0, v)[1]), f(0, v), color="ink", width=0.8)
        if whole:
            c.text((3.84, f(0, v)[1]), f"{v:.0f}".replace("-", "\N{MINUS SIGN}"), pos="left", gap=2)
    e = np.linspace(LOW + 0.004, HIGH - 0.004, 500)
    x = np.minimum(crowd2(e), 3.1)
    for s, ink in ((-1, FULLC), (1, BAND)):
        pts = [f(a, s * b) for a, b in zip(x, e, strict=True)]
        c.path(pts, color=ink, width=1.8)
        c.polygon([f(0, s * e[0]), *pts, f(0, s * e[-1])], color=None, fill=tint(ink, 0.8), layer=BACK)
    say(c, 6.6, f(0, -1.5)[1], "filled", pos="right")
    say(c, 6.6, f(0, 1.5)[1], "empty", pos="right")
    say(c, 4.15, 6.8, "energy in eV", pos="right")
    c.label((9.9, 0.9), "g(E)", pos="right", gap=4)

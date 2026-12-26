"""O3, Chapter 4, fig:sup-bigger. The minus on oxygen pushes the electron clouds of the bonds near it. A drawing, not a computation."""

from _o3_04 import GREY, RICH, UNDER, charge, math, np, page, tint, words

from chb.figlib import FULL, figure

H = 2.85
CLOUD = "#B45309"


def oval(p, q, wide, shift=0.0, n=40):
    """A cloud round the bond from p to q, moved along the bond by shift."""
    p, q = np.array(p, float), np.array(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    w = np.array([-u[1], u[0]])
    m, a = (p + q) / 2 + shift * u, 0.29 * np.linalg.norm(q - p)
    return [tuple(m + a * math.cos(t) * u + wide * math.sin(t) * w) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]


def bond(c, p, q, shift, wide=0.17):
    c.polygon(oval(p, q, wide, shift), color=CLOUD, width=0.7, fill=tint(CLOUD, 0.72))
    c.path(oval(p, q, wide), color="ink", width=0.6, dash="densely dotted", closed=True)


def way(p, angle, length):
    return (p[0] + length * math.cos(math.radians(angle)), p[1] + length * math.sin(math.radians(angle)))


@figure("o3-04-bigger-alkyl-spreads-charge", size=(FULL, H), kind="structure",
        alt="Two anions in the gas. In methoxide the clouds of three bonds near the oxygen atom are moved a little away from the minus. In the anion of tert-butanol the clouds "
            "of twelve bonds are moved, the near ones more than the far ones. Dotted lines show the clouds without the minus.")
def two(c):
    page(c, FULL, H)
    for x, big in ((2.55, False), (9.35, True)):
        o, m = (x, 5.95), (x, 4.75)
        c.circle(o, 0.62, fill=tint(RICH, 0.75), color=None, layer=UNDER)
        c.segment((x, 5.68), (x, 5.02), color="ink", width=1.1)
        words(c, *o, r"$\mathrm{O}$")
        charge(c, x + 0.42, 6.32)
        words(c, *m, r"$\mathrm{C}$")
        for a in (200, 270, 340):
            p = way(m, a, 1.5 if big else 1.25)
            bond(c, m, p, 0.14)
            words(c, *p, r"$\mathrm{C}$" if big else r"$\mathrm{H}$")
            if big:
                for b in (a - 58, a, a + 58):
                    q = way(p, b, 1.08)
                    bond(c, p, q, 0.09, 0.14)
                    words(c, *q, r"$\mathrm{H}$")
    words(c, 2.55, 1.0, "methoxide:")
    words(c, 2.55, 0.5, "three clouds give way")
    words(c, 5.4, 5.6, "the cloud without", GREY)
    words(c, 5.4, 5.15, "the minus: dotted", GREY)
    words(c, 9.35, 0.5, r"anion of \textit{tert}-butanol: twelve clouds give way")

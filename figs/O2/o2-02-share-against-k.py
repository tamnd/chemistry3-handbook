"""O2, Chapter 2, fig:add-share-curve. The share K/(1 + K) over eight powers of ten, with the energy at 25 °C below."""

from _o2_02 import CENTRE, FULL, K, RT, figure, math, page, share

H = 3.3
X0, X1, Y0, Y1 = 1.55, 13.0, 2.45, 7.75


def x_of(k):
    return X0 + (X1 - X0) * (math.log10(k) + 4) / 8


def y_of(s):
    return Y0 + (Y1 - Y0) * s


@figure("o2-02-share-against-k", size=(FULL, H), aspect="auto", kind="graph",
        alt="A curve in the form of an S. The horizontal axis is the constant from 10 to the power minus 4 to 10 to the power 4. A second line below has the energy "
            "from +22.8 to -22.8 kJ/mol. The upright axis is the share from 0 to 100 percent. Acetone lies at 0.20 percent, ethanal at 55 percent and "
            "methanal at 99.95 percent. The curve goes through 50 percent where the constant is 1 and the energy is zero.")
def share_curve(c):
    page(c, FULL, H)
    for s in (0, 0.25, 0.5, 0.75, 1):
        c.segment((X0, y_of(s)), (X1, y_of(s)), color="light", width=0.5)
        c.text((X0 - 0.12, y_of(s)), f"{100 * s:.0f}", pos="left", gap=0, size="footnotesize")
    for e in range(-4, 5):
        x = x_of(10.0 ** e)
        c.segment((x, Y0), (x, Y0 - 0.1), color="ink", width=0.5)
        c.text((x, Y0 - 0.38), f"$10^{{{e}}}$" if e else "$1$", size="footnotesize")
        c.segment((x, 1.05), (x, 1.15), color="ink", width=0.5)
        g = -RT * math.log(10) * e
        c.text((x, 0.75), f"${g:+.1f}$" if e else "$0$", size="footnotesize")
    c.arrow((X0, Y0), (X0, Y1 + 0.4), width=0.5)
    c.arrow((X0, Y0), (X1 + 0.35, Y0), width=0.5)
    c.arrow((X1, 1.15), (X0 - 0.35, 1.15), width=0.5)
    c.text((0.35, (Y0 + Y1) / 2), r"\rotatebox{90}{share of the hydrate, \%}")
    c.text(((X0 + X1) / 2, 1.62), r"the constant $K_\mathrm{h}$")
    c.text(((X0 + X1) / 2, 0.22), r"$\Delta G^\circ$ at 25 °C, kJ/mol")
    c.segment((x_of(1), Y0), (x_of(1), y_of(0.5)), color="muted", dash="dashed", width=0.6)
    c.curve([(x_of(10 ** (-4 + 8 * i / 240)), y_of(share(10 ** (-4 + 8 * i / 240)))) for i in range(241)])
    for name, words, dx, dy, pos in (("methanal", "methanal, 99.95 \\%", 0, -0.35, "below"), ("ethanal", "ethanal, 55 \\%", 0.2, 0, "right"),
                                     ("acetone", "acetone, 0.20 \\%", 0, 0.35, "above")):
        p = (x_of(K[name]), y_of(share(K[name])))
        c.circle(p, 0.1, color="ink", width=0.8, fill=CENTRE)
        c.text((p[0] + dx, p[1] + dy), r"\strut " + words, pos=pos, gap=0)

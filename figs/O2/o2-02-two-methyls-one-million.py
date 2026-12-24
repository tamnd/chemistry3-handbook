"""O2, Chapter 2, fig:add-two-methyls. The hydrates of methanal, ethanal and acetone as heights over their C=O forms."""

from _o2_02 import CENTRE, FULL, GREY, K, ce, figure, height, number, page, say

H = 3.1
ZERO, UNIT = 3.95, 0.145


@figure("o2-02-two-methyls-one-million", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="One grey line at zero stands for the C=O form of each substance. The hydrate of methanal lies at -18.8, that of ethanal at -0.5 and that of "
            "acetone at +15.4 kJ/mol. Between them two arrows go up: one methyl group more, +18.4 and +15.9. From end to end the constant falls by a factor "
            "of one million.")
def two_methyls(c):
    page(c, FULL, H)
    y = lambda g: ZERO + UNIT * g
    c.segment((1.5, ZERO), (12.0, ZERO), color=GREY, width=1.0, dash="dashed")
    say(c, 12.1, ZERO + 0.2, "the C=O", "forms", pos="right", colour="mutedtext")
    for g in (-20, -10, 0, 10, 20):
        c.segment((1.2, y(g)), (1.3, y(g)), width=0.5)
        c.text((1.12, y(g)), f"${g:+d}$" if g else "$0$", pos="left", gap=0, size="footnotesize")
    c.arrow((1.3, y(-23)), (1.3, y(24)), width=0.5)
    c.text((0.2, ZERO), r"\rotatebox{90}{$\Delta G^\circ$ at 25 °C, kJ/mol}")
    xs = (2.7, 6.6, 10.5)
    names = ("methanal", "ethanal", "acetone")
    hydrates = (ce("CH2(OH)2"), ce("CH3CH(OH)2"), ce("(CH3)2C(OH)2"))
    g = [height(K[n]) for n in names]
    for x, n, f, v in zip(xs, names, hydrates, g):
        c.segment((x - 0.85, y(v)), (x + 0.85, y(v)), color=CENTRE, width=2.2)
        c.text((x, y(v) + (0.3 if n != "ethanal" else -0.3)), number(v, 1) + " kJ/mol")
        c.text((x, y(v) + (0.76 if n != "ethanal" else -0.75)), f)
        c.text((x, 0.2), r"\strut " + n)
    for a in (0, 1):
        xa = (xs[a] + xs[a + 1]) / 2
        c.segment((xs[a] + 0.85, y(g[a])), (xa + 0.2, y(g[a])), color="muted", width=0.5)
        c.segment((xa - 0.2, y(g[a + 1])), (xs[a + 1] - 0.85, y(g[a + 1])), color="muted", width=0.5)
        c.arrow((xa, y(g[a])), (xa, y(g[a + 1])), color="#B45309", width=1.3)
        t = f"$+{g[a + 1] - g[a]:.1f}$"
        say(c, xa - 0.12, y(g[a]) + 2.05 if a == 0 else y(g[a]) + 1.7, "one methyl", "group more", t, pos="left", colour="#B45309")

"""S13, Chapter 3, fig:zed-isotope-builder. The three isotopes of neon in the air and their shares (refs/iaealivechart2026.yaml)."""

from _s13 import NONMETAL, nucleus, page

from chb.figlib import FULL, figure, tint

SHARES = {10: 90.48, 11: 0.27, 12: 9.25}      # percent
assert abs(sum(SHARES.values()) - 100) < 0.01


@figure("s13-03-isotope-builder", size=(FULL, 2.35), kind="particles",
        alt=("Three nuclei with ten protons. Neon-20 has ten neutrons, and 90.48 percent of neon atoms are like it. Neon-21 has "
             "eleven neutrons and 0.27 percent. Neon-22 has twelve neutrons and 9.25 percent. Bars show the shares."))
def neon(c):
    page(c, FULL, 2.35)
    c.segment((0.6, 1.05), (12.9, 1.05), color="ink", width=0.8)
    for x, n in ((2.0, 10), (6.4, 11), (10.8, 12)):
        nucleus(c, x, 4.35, 10, n, 0.24)
        c.label((x, 0.65), rf"{{}}^{{{10 + n}}}\mathrm{{Ne}}", pos="center")
        c.text((x, 0.18), f"10 p and {n} n", pos="center", size="footnotesize", color="mutedtext")
        h = 1.7 * SHARES[n] / 100
        c.path([(x - 0.45, 1.05), (x + 0.45, 1.05), (x + 0.45, 1.05 + h), (x - 0.45, 1.05 + h)], closed=True, color=NONMETAL, width=0.8,
               fill=tint(NONMETAL, 0.5))
        c.text((x + 0.6, 1.4), rf"{SHARES[n]:.2f}\,\%", pos="right", gap=0, size="footnotesize")

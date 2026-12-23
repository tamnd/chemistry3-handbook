"""A2, Chapter 3, fig:twp-isotope-shares. For nine elements: the atoms that are one or two units heavier, for 100 atoms of the lightest isotope."""

from _a2_03 import FULL, ISOTOPES, MASS, STRUT, figure, page


@figure("a2-03-isotope-shares", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A bar chart for H, C, N, O, S, Cl and Br. Open bars are for isotopes one unit heavier: 0.012, 1.08, 0.37, 0.04 "
            "and 0.79. Filled bars are for isotopes two units heavier: 0.21 for O, 4.47 for S, 32.0 for Cl and 97.3 for Br. "
            "Only the bars of chlorine and bromine are tall.")
def isotope_shares(c):
    page(c, FULL, 2.7)
    x0, y0, high = 1.3, 1.0, 4.7
    for h in range(0, 101, 20):
        c.segment((x0, y0 + high * h / 100), (13.2, y0 + high * h / 100), color="ink" if h == 0 else "#D6D3D1", width=0.7)
        c.text((x0 - 0.15, y0 + high * h / 100), STRUT + str(h), pos="left", gap=0, color="mutedtext")
    c.text((0.2, 6.25), STRUT + "for 100 atoms of the lightest isotope", pos="right", gap=0)
    for k, a in enumerate(("H", "C", "N", "O", "S", "Cl", "Br")):
        x = x0 + 0.85 + 1.68 * k
        first, *more = ISOTOPES[a]
        for m, p in more:
            up, h = round(m - first[0]), 100 * p / first[1]
            two = a in ("O", "S")
            at = x + ((-0.36 if up == 1 else 0.36) if two else 0)
            c.polygon([(at - 0.3, y0), (at + 0.3, y0), (at + 0.3, y0 + high * h / 100), (at - 0.3, y0 + high * h / 100)], color="ink",
                      width=0.8, fill=MASS if up == 2 else "white")
            c.text((at, y0 + high * h / 100 + 0.26), STRUT + (f"{h:.3f}" if h < 0.02 else f"{h:.1f}" if h > 10 else f"{h:.2f}"), size="footnotesize")
        c.text((x, 0.55), STRUT + a, size="large")
    for y, fill, words in ((5.0, "white", "one unit heavier"), (4.4, MASS, "two units heavier")):
        c.polygon([(2.0, y - 0.15), (2.45, y - 0.15), (2.45, y + 0.15), (2.0, y + 0.15)], color="ink", width=0.8, fill=fill)
        c.text((2.65, y), STRUT + words, pos="right", gap=0)

"""O3, Chapter 12: count the protons."""

from _o3_12_draw import FULL, page, FREE, math, RICH, words, figure


@figure("o3-12-count-the-protons", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="A table of four acids. Ethanoic acid: one proton, two places. A chain with two acid groups: two and two. The "
            "oxonium ion: three and one. The ammonium ion: four and one. The last columns give lg k minus lg p, and pKa plus "
            "lg of p over q.")
def count_the_protons(c):
    page(c, FULL, 2.45)
    heads = (("acid", 2.0), ("$p$", 4.6), ("$q$", 5.9), ("instead of $\\lg k_\\mathrm{HA}$", 8.4), ("instead of p$K_\\mathrm{a}$", 11.7))
    table = (("CH$_3$COOH", 1, 2), ("HOOC\u2013R\u2013COOH", 2, 2), ("H$_3$O$^+$", 3, 1), ("NH$_4^+$", 4, 1))
    for t, x in heads:
        words(c, x, 5.6, t)
    c.segment((0.3, 5.2), (13.3, 5.2), color="ink", width=1.0)
    for i, (name, p, q) in enumerate(table):
        y = 4.6 - 0.95 * i
        if i % 2 == 0:
            c.polygon([(0.3, y - 0.46), (13.3, y - 0.46), (13.3, y + 0.46), (0.3, y + 0.46)], fill="#F3F4F6", color=None, layer=0)
        words(c, 2.0, y, name)
        words(c, 4.6, y, str(p), FREE)
        words(c, 5.9, y, str(q), RICH)
        u, v = math.log10(p), math.log10(p / q)
        words(c, 8.4, y, "$\\lg k_\\mathrm{HA}" + (f" - {u:.2f}" if u else "") + "$")
        words(c, 11.7, y, "p$K_\\mathrm{a}" + (f" {'+' if v > 0 else '-'} {abs(v):.2f}" if abs(v) > 1e-9 else "") + "$")
    c.segment((0.3, 1.27), (13.3, 1.27), color="ink", width=0.8)
    words(c, 6.8, 0.75, "$\\lg (k_\\mathrm{HA}/p)$ against $\\mathrm{p}K_\\mathrm{a} + \\lg (p/q)$", "mutedtext")
